import random


def highscores(dct: dict) -> dict:
    ndict = {}
    avg = sum(dct.values()) / len(dct)
    for elem in dct:
        if dct[elem] > avg:
            ndict.update({elem: dct[elem]})
    return ndict


def lsttodict(lst: list) -> dict:
    res = {}
    for elem in lst:
        res.update({elem: random.randint(0, 1000)})
    return res


def keepcap(lst: list) -> list:
    newlst = []
    for words in lst:
        if words[0].isupper():
            newlst += [words]
    return newlst


def lstcap(lst: list) -> list:
    i = 0
    newlst = []
    while i < len(lst):
        newlst += [lst[i].capitalize()]
        i += 1
    return newlst


if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    lst = ['Alice', 'bob', 'Charlie',
           'dylan', 'Emma', 'Gregory',
           'john', 'kevin', 'Liam']
    print(f"Initial list of players: {lst}")
    lstcp = lstcap(lst)
    print(f"New list with all names capitalized: {lstcp}")
    lstcpnly = keepcap(lst)
    print(f"New list of capitalized names only: {lstcpnly}\n")
    dico = lsttodict(lstcp)
    print(f"Score dict: {dico}")
    avg = round(sum(dico.values()) / len(dico), 2)
    print(f"Score average is {avg}")
    print(f"High scores: {highscores(dico)}")
