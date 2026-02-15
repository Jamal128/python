def ft_achievement_tracker():
    print("=== Achievement Tracker System ===\n")
    alice = set([
        "first_kill",
        "level_10",
        "treasure_hunter",
        "speed_demon"
    ])
    bob = set([
        "first_kill",
        "level_10",
        "boss_slayer",
        "collector"
    ])
    charlie = set([
        "level_10",
        "treasure_hunter",
        "boss_slayer",
        "speed_demon",
        "perfectionist"
    ])
    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")
    print("\n=== Achievement Analytics ===")
    all_unique = alice.union(bob).union(charlie)
    print(f"All unique achievements: {all_unique}")
    print(f"Total unique achievements: {len(all_unique)}\n")
    all_common = alice.intersection(bob).intersection(charlie)
    print(f"Common to all players: {all_common}")
    all_rare = (
        all_unique
        .difference(alice.intersection(bob))
        .difference(alice.intersection(charlie))
        .difference(bob.intersection(charlie))
    )
    print(f"Rare achievements (1 player): {all_rare}")
    alice_vs_bob=bob.intersection(alice)
    print(f"\nAlice vs Bob common: {alice_vs_bob}")
    alice_unique = alice.difference(bob)
    print(f"Alice unique: {alice_unique}")
    bob_unique = bob.difference(alice)
    print(f"Bob unique: {bob_unique}")

if __name__ == "__main__":
    ft_achievement_tracker()