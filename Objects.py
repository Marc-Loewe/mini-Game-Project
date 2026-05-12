

def in_area(x, y, area):
    x1, x2, y1, y2 = area
    return x1 <= x <= x2 and y1 <= y <= y2



# Szene: Lobby


REGAL_AREA = (109, 177, -157, -16)
EISENTUER_LOBBY_AREA = (-910, -622, -316, -20)


def klick_regal(x, y, current_scene, inventar):
    if current_scene != "lobby":
        return

    if in_area(x, y, REGAL_AREA):
        if "schluessel" not in inventar:
            inventar.append("schluessel")


def klick_eisentuer(x, y, current_scene, inventar):
    if current_scene != "lobby":
        return None

    if in_area(x, y, EISENTUER_LOBBY_AREA):
        if "schluessel" in inventar:
            return "labor"

    return None



# Szene: Labor


DESKTOP_AREA = (-321, -258, -137, -99)
TV_AREA = (-93, -57, -93, -47)
GLASS_AREA = (281, 322, -167, -133)
EISENTUER_LABOR_AREA = (620, 862, -339, -48)


def klick_labor(x, y, current_scene):
    if current_scene != "labor":
        return None

    if in_area(x, y, DESKTOP_AREA):
        return "desktop"

    if in_area(x, y, TV_AREA):
        return "tv"

    if in_area(x, y, GLASS_AREA):
        return "glass"

    if in_area(x, y, EISENTUER_LABOR_AREA):
        return "bomb"

    return None



# Szene: Bombe


EISENTUER_BOMB_AREA = (-922, -662, -388, -24)
BOMBE_AREA = (-82, 33, -388, -256)


def klick_bomb_szene(x, y, current_scene):
    if current_scene != "bomb":
        return None

    if in_area(x, y, EISENTUER_BOMB_AREA):
        return "labor"

    if in_area(x, y, BOMBE_AREA):
        return "bombe"

    return None