# Настройки мира
WIDTH, HEIGHT = 20, 12
WALL_DENSITY = 0.12
ENEMIES = 5
SEED = None  # Можно поставить число для детерминированности, например 42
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
