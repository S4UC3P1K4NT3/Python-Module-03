import math


def get_player_pos() -> tuple[float, float, float]:
    rawinput = input("Enter new coordinates as floats in format 'x,y,z': ")
    coords = []
    actual = ""
    syntax = 0
    for char in rawinput:
        if char == ',':
            syntax += 1
    if syntax != 2:
        print("Invalid syntax")
        return get_player_pos()
    for char in rawinput:
        if char == ',':
            try:
                coords += [float(actual)]
            except ValueError as err:
                print(f"Error on parameter '{actual}': {err}")
                return get_player_pos()
            actual = ""
        else:
            actual += char
    try:
        coords += [float(actual)]
    except ValueError as err:
        print(f"Error on parameter '{actual}': {err}")
        return get_player_pos()
    return (coords[0], coords[1], coords[2])


if __name__ == "__main__":
    coords = get_player_pos()
    print(f"Got a first tuple: {coords}")
    print(f"It includes: X={coords[0]}, Y={coords[1]}, Z={coords[2]}")
    dist = round(math.sqrt((0 - coords[0])**2 +
                           (0 - coords[1])**2 +
                           (0 - coords[2])**2), 4)
    print("Distance to center: "
          f"{dist}\n")
    print("Get a second set of coordinates")
    coords2 = get_player_pos()
    dist = round(math.sqrt((coords2[0] - coords[0])**2 +
                           (coords2[1] - coords[1])**2 +
                           (coords2[2] - coords[2])**2), 4)
    print("Distance between the 2 sets of coordinates:"
          f"{dist}")
