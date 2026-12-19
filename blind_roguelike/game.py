from .items import Item, manage
from . import effects
from . import config as cfg
from .combat import strike
from .enemies import Enemy, DELTAS, adjacent, distance
from .player import Player
from .world import generate, stream, reachable


class Game:
    def __init__(self, seed, width=cfg.WIDTH, height=cfg.HEIGHT, name="", story=""):
        self.seed, self.width, self.height = seed, width, height
        self.player = Player(name, story)
        self.turn = self.floor = 0
        self.events = []
        self.cause = None
        self.descend()

    def descend(self):
        self.floor += 1
        self.senses = stream(self.seed, self.floor, "senses")
        self.moves = stream(self.seed, self.floor, "moves")
        self.rng = stream(self.seed, self.floor, "combat")
        self.trees = set()
        (self.walls, self.player.pos, monsters, self.items,
         self.pit, self.chests) = generate(self.seed, self.floor, self.width, self.height)
        self.enemies = [Enemy(*m, floor=self.floor) for m in monsters]

    def log(self, key, *args):
        self.events.append((key, args))

    def enemy_at(self, pos):
        return next((e for e in self.enemies if e.pos == pos), None)

    def free(self, pos):
        x, y = pos
        return (0 <= x < self.width and 0 <= y < self.height
                and pos not in self.walls and pos not in self.trees and not self.enemy_at(pos))

    def grant_xp(self, amount):
        p = self.player
        p.xp += amount
        while p.xp >= p.level * cfg.XP_STEP:
            p.xp -= p.level * cfg.XP_STEP
            p.level += 1
            p.max_hp += cfg.LEVEL_HEALTH
            p.hp = min(p.max_hp, p.hp + cfg.LEVEL_HEALTH)
            p.points += 1
            self.log("level", p.level)

    def collect(self):
        p = self.player
        chest = p.pos in self.chests
        if chest:
            self.log("found_chest")
        for key in (self.chests if chest else self.items).pop(p.pos, []):
            if key == "compass" and p.find(key):
                continue
            item = Item(key)
            p.inventory.append(item)
            self.log("pickup", item)
            self.grant_xp(cfg.XP_LOOT["chest" if chest else item.slot or key])
        if p.pos == self.pit:
            self.log("pit_found")
            self.grant_xp(p.level * cfg.XP_STEP - p.xp)
            self.descend()

    def plant(self):
        p = self.player
        if not p.find("tree_seed"):
            self.log("plant_fail_no_seed")
            return False
        for k in DELTAS:
            pos = adjacent(p.pos, k)
            if self.free(pos) and pos != self.pit and pos not in self.items and pos not in self.chests:
                paths = reachable(p.pos, self.walls | self.trees | {pos}, self.width, self.height, self.pit)
                if not ({self.pit, *self.items, *self.chests} <= paths.keys()):
                    continue
                self.trees.add(pos)
                p.inventory.remove(p.find("tree_seed"))
                self.log("plant_success")
                self.grant_xp(cfg.XP_LOOT["tree"])
                return True
        self.log("plant_fail_no_space")
        return False

    def attack(self, enemy, heavy):
        p = self.player
        cost = cfg.HEAVY_COST if heavy else p.weapon.cost
        if p.stamina < cost:
            self.log("tired")
            return False
        self.noise = cfg.ATTACK_NOISE
        p.stamina -= cost
        if not enemy:
            self.log("air")
            return True
        result, damage = strike(self.rng, p.weapon.value + p.strength, p.agility,
                                enemy.defense, enemy.dodge, heavy, bonus=p.weapon.accuracy)
        self.log(result)
        enemy.hp = max(0, enemy.hp - damage)
        if not enemy.hp:
            self.enemies.remove(enemy)
            p.kills += 1
            self.log("fall")
            self.log("gain", enemy.xp)
            self.grant_xp(enemy.xp)
        return True

    def action(self, key, arg):
        p = self.player
        if key in DELTAS:
            pos = adjacent(p.pos, key)
            enemy = self.enemy_at(pos)
            if enemy:
                return self.attack(enemy, False)
            if self.free(pos):
                p.pos = pos
                self.noise = cfg.STEP_NOISE
                self.log(self.senses.choice(("step1", "step2", "step3")))
                self.collect()
            else:
                self.log("touch_tree" if pos in self.trees else self.senses.choice(("bump_wall", "rough")))
        elif key in ("f", "h") and arg in DELTAS:
            return self.attack(self.enemy_at(adjacent(p.pos, arg)), key == "h")
        elif key in ("u", "e", "x"):
            return manage(self, key, arg)
        elif key == "p":
            return self.plant()
        elif key == "i":
            self.log("inventory")
        elif key == "k":
            return True  # Sample sounds after movement.
        elif key == "r":
            p.recover(cfg.REST)
            self.log("rest")
        elif key == "b":
            self.log("guard")
        else:
            self.log("invalid")
            return False
        return True

    def respond(self, enemy, guard):
        p = self.player
        pos = enemy.step(self)
        if pos != p.pos:
            enemy.pos = pos
            return
        result, damage = strike(self.rng, enemy.power, cfg.ATTRIBUTE, p.defense,
                                p.agility * cfg.DODGE * (cfg.SLOW if "slow" in p.effects else 1), guard=guard)
        self.log("incoming_" + result, damage)
        p.hurt(damage)
        if not p.hp:
            self.cause = "wounds"
        elif damage and self.rng.random() < cfg.PROC:
            self.pending.append((enemy.effect, enemy.kind))

    def listen(self):
        p = self.player
        radius = cfg.LISTEN_RADIUS + p.perception - cfg.ATTRIBUTE
        heard = []
        if distance(p.pos, self.pit) <= radius:
            self.log("heard", "draft", direction(p.pos, self.pit))
        for e in self.enemies:
            d = distance(p.pos, e.pos)
            if d > radius:
                continue
            accuracy = min(cfg.HEARING_CAP, 1 - d / (radius + 1) + p.perception * cfg.HEARING_GAIN)
            clear = d == 1 or self.senses.random() < accuracy
            sound = "sound_" + e.kind if clear else "muffled"
            bearing = direction(p.pos, e.pos) if clear else "unclear"
            band = "close" if d == 1 else "near" if d <= cfg.NEAR else "far"
            heard.append((d, sound, bearing, band))
        if not heard and distance(p.pos, self.pit) > radius:
            self.log("listen_silent")
            return
        if heard:
            self.log("sources", len(heard))
        for _, *parts in sorted(heard):
            self.log("heard", *parts)

    def act(self, key, arg=None):
        self.noise = 0
        self.events = []
        if not self.player.hp or not self.action(key, arg):
            return False
        self.turn += 1
        nearby = self.adjacent_count()
        self.pending = []
        for enemy in self.enemies:
            if not self.player.hp:
                break
            self.respond(enemy, key == "b")
        if self.player.hp:
            effects.tick(self)
        if self.player.hp:
            for effect, source in self.pending:
                if effect not in self.player.effects:
                    self.log("afflicted", effect)
                effects.apply(self.player, effect, source)
            if key == "k":
                self.listen()
            elif self.adjacent_count() > nearby:
                self.log(self.senses.choice(("warning", "warning2")))
        return True

    def adjacent_count(self):
        return sum(distance(self.player.pos, e.pos) == 1 for e in self.enemies)


def direction(origin, target):
    x, y = origin
    dx, dy = target[0] - x, target[1] - y
    return "dir_" + ("n" if dy < 0 else "s" if dy else "") + ("w" if dx < 0 else "e" if dx else "")
