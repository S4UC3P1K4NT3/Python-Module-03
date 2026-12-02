import sys


def avg(scores: list) -> float:
    total = sum(scores) / len(scores)
    return total


def checkint(val: int) -> int:
    try:
        int(val)
        return True
    except ValueError:
        return False


def main():
    i = 1
    j = 0
    lst = []
    print("=== Player Score Analytics ===")
    while i < len(sys.argv):
        if not checkint(sys.argv[i]):
            print(f"Invalid parameter: '{sys.argv[i]}'")
        else:
            lst += [int(sys.argv[i])]
            j += 1
        i += 1
    if j > 0:
        print(f"Scores processed: {lst}")
        print(f"Total players: {len(sys.argv) - 1}")
        print(f"Total score: {sum(lst)}")
        print(f"Average score: {avg(lst)}")
        print(f"High score: {max(lst)}")
        print(f"Low score: {min(lst)}")
        print(f"Score range: {max(lst) - min(lst)}")
    else:
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...")


if __name__ == "__main__":
    main()
