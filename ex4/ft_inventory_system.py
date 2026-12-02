import sys


def rightvalue(elem: str) -> bool:
    i = 0
    for char in elem:
        if char == ':':
            i += 1
    if i == 1:
        return True
    else:
        return False


def check4dupes(elem: str, dct: dict) -> bool:
    try:
        if dct[getkey(elem)]:
            return False
    except KeyError:
        return True
    return True


def getvalue(elem: str) -> int:
    i = 0
    for char in elem:
        if char == ':':
            break
        i += 1
    return int(elem[i+1:])


def getkey(elem: str) -> str:
    i = 0
    for char in elem:
        if char == ':':
            break
        i += 1
    return elem[:i]


def dictfill() -> dict:
    res: dict = {}
    for elem in sys.argv[1:]:
        if rightvalue(elem) and check4dupes(elem, res):
            try:
                res.update({getkey(elem): getvalue(elem)})
            except ValueError as err:
                print(f"Quantity error for '{getkey(elem)}': {err}")
        elif check4dupes(elem, res):
            print(f"Error - invalid parameter '{elem}'")
        else:
            print(f"Redundant item '{getkey(elem)}' - discarding")
    return res


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inv = dictfill()
    print(f"Got inventory: {inv}")
    print(f"Item list: {list(inv.keys())}")
    print(f"Total quantity of the {len(list(inv.keys()))} items:"
          f" {sum(inv.values())}")
    if len(inv) > 0:
        max = list(inv.values())[0]
        maxstr = list(inv.keys())[0]
        min = list(inv.values())[0]
        minstr = list(inv.keys())[0]
        for elem in inv:
            print(f"Item {elem} represents "
                  f"{round(inv[elem] / sum(inv.values()) * 100, 1)}%")
            if inv[elem] > max:
                max = inv[elem]
                maxstr = elem
            if inv[elem] < max:
                min = inv[elem]
                minstr = elem
            print(f"Item most abundant: {maxstr} with quantity {max}")
            print(f"Item Item least abundant: {minstr} with quantity {min}")
    inv.update({'magic_item': 1})
    print(f"Updated inventory: {inv}")
