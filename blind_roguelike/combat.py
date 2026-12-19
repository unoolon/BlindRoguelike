from . import config as cfg


def strike(rng, power, agility, defense, dodge, heavy=False, guard=False, bonus=0):
    low, high = cfg.HIT_LIMITS
    hit = cfg.ACCURACY + agility * cfg.AIM + bonus - heavy * cfg.HEAVY_PENALTY
    if rng.random() >= max(low, min(high, hit)):
        return "miss", 0
    if rng.random() < min(cfg.DODGE_LIMIT, max(0, dodge)):
        return "dodge", 0
    damage = power + rng.randint(-cfg.VARIANCE, cfg.VARIANCE) - defense
    if heavy:
        damage *= cfg.HEAVY_POWER
    critical = rng.random() < cfg.CRIT
    if critical:
        damage *= cfg.CRIT_POWER
    if guard:
        damage *= cfg.GUARD
    return ("critical" if critical else "hit"), max(1, round(damage))
