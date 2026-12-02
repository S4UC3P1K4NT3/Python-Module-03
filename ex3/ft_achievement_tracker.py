import random


def gen_player_achievements():
    achvmnts = set(['Crafting Genius', 'Strategist', 'World Savior',
                    'Speed Runner', 'Survivor', 'Master Explorer',
                    'Treasure Hunter', 'Unstoppable', 'First Steps',
                    'Collector Supreme', 'Untouchable', 'Sharp Mind',
                    'Boss Slayer'])
    Alice = set(random.choices(list(achvmnts), k=13))
    Bob = set(random.choices(list(achvmnts), k=13))
    Charlie = set(random.choices(list(achvmnts), k=13))
    Dylan = set(random.choices(list(achvmnts), k=13))
    print(f"Player Alice: {Alice}")
    print(f"Player Bob: {Bob}")
    print(f"Player Charlie: {Charlie}")
    print(f"Player Dylan: {Dylan}\n")
    print(f"All distinct achievemens: {achvmnts}\n")
    print(f"Common achievements: {Alice & Bob & Charlie & Dylan}\n")
    print(f"Only Alice has: {achvmnts - Dylan - Charlie - Bob & Alice}")
    print(f"Only Bob has: {achvmnts - Dylan - Charlie - Alice & Bob}")
    print(f"Only Charlie has: {achvmnts - Dylan - Alice - Bob & Charlie}")
    print(f"Only Dylan has: {achvmnts - Alice - Charlie - Bob & Dylan}\n")
    print(f"Alice is missing: {achvmnts - Alice}")
    print(f"Bob is missing: {achvmnts - Bob}")
    print(f"Charlie is missing: {achvmnts - Charlie}")
    print(f"Dylan is missing: {achvmnts - Dylan}")


if __name__ == "__main__":
    print("=== Achievement Tracker System ===\n")
    gen_player_achievements()
