import typing
import random


def gen_event(numbers: int) -> typing.Generator[tuple[str, str], None, None]:
    players = ["dylan", "charlie", "bob", "alice"]
    actions = ["move", "grab", "run", "release", "swim", "sleep", "climb"]
    for i in range(numbers):
        yield (random.choices(players)[0], random.choices(actions)[0])


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    moves = gen_event(1000)
    compt = 0
    for acts in moves:
        print(f"Event {compt}: Player {acts[0]} did action {str(acts[1])}")
        compt += 1
    print("Built list of 10 events: ", end='')
    moves = gen_event(10)
    lst = []
    for acts in moves:
        lst += [acts]
    print(f"{lst}")
    while len(lst) > 0:
        print("Got event from list: "
              f"{lst.pop(random.randint(0, len(lst) - 1))}")
        print(f"Remains in list: {lst}")
