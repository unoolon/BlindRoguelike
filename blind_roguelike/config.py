# Настройки мира
WIDTH, HEIGHT = 20, 12
WALL_DENSITY = 0.12
ENEMIES = 5
LISTEN_RADIUS = 5  # радиус "прислушивания" (манхэттенов)

HEALTH = STAMINA = 100
ATTRIBUTE = 5
COST, HEAVY_COST, REST = 5, 15, 15
HEAVY_POWER, HEAVY_PENALTY = 1.5, .18
GUARD, CRIT, CRIT_POWER = .5, .05, 2
ACCURACY, AIM, DODGE = .73, .025, .02
HIT_LIMITS, DODGE_LIMIT = (.15, .97), .55
VARIANCE, FISTS = 2, 2
XP_STEP = 10
XP_LOOT = dict(compass=3, armor=5, weapon=7, chest=4, tree=6)

# HP, power, defense, XP, dodge, on-hit effect
MONSTERS = {
    "goblin": (25, 6, 1, 15, .05, "bleed"),
    "slime": (35, 4, 2, 10, .02, "slow"),
    "bat": (12, 3, 0, 8, .28, "poison"),
    "skeleton": (40, 8, 3, 25, .04, "bleed"),
}
EFFECTS = {"bleed": (3, 2), "poison": (5, 3), "slow": (3, 0)}
PROC, SLOW = .15, .5

# Slot, magnitude, tactile description, rarity, accuracy modifier
GEAR = {
    "fists": ("weapon", FISTS, "bare", 0, 0),
    "club": ("weapon", 4, "wood", 1, 0),
    "dagger": ("weapon", 6, "metal", 2, .06),
    "sword": ("weapon", 9, "metal", 3, .03),
    "axe": ("weapon", 13, "heavy", 4, -.08),
    "cloth": ("armor", 1, "soft", 1, 0),
    "leather": ("armor", 3, "soft", 2, 0),
    "mail": ("armor", 5, "heavy", 3, 0),
    "iron": ("armor", 8, "heavy", 4, 0),
    "ring_strength": ("ring", 3, "round", 3, 0),
    "boots_speed": ("boots", 2, "soft", 3, 0),
}
POTIONS = {"potion_small": 25, "potion_large": 60, "energy": 40, "antidote": 0}
LEVEL_HEALTH = 10
STEP_NOISE, ATTACK_NOISE = 3, 8
HEARING_GAIN, HEARING_CAP = .08, .98
NEAR = 3

DEPTH_CAP, HP_GROWTH, POWER_GROWTH = 12, .06, .04
STRONG_WEIGHT = .14
RARITY_WEIGHTS = (10, 6, 3, 1)
RARE_GROWTH = .38
SAFE_DISTANCE = 2
MAX_CHESTS, MAX_LOOT = 3, 2
