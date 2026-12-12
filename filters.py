AGE_GROUPS = {"1": (10, 14), "2": (15, 19), "3": (20, 30)}

def load_players(path):
    with open(path) as f:
        rows = [line.strip().split(",") for line in f if line.strip()]
    return [(n, s, int(a)) for n, s, a in rows]

def by_sport(players, sport):
    return list(filter(lambda p: p[1].lower() == sport.lower(), players))

def by_age(players, low, high):
    return list(filter(lambda p: low <= p[2] <= high, players))
