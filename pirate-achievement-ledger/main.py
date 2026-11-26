# Cpt. Dirtycode: If nobody writes down your heroic mistake, was it really heroic?

# ---------------------------------------------------------------------------
# Pirate Achievement Ledger
#
# A tiny achievement system for a pirate game.
# The ledger lives only while the program runs. Nothing is saved to disk.
# Close the program and the captain forgets everything. Very convenient.
# ---------------------------------------------------------------------------

# Every achievement is worth this many gold doubloons.
POINTS_PER_ACHIEVEMENT = 10

# The ledger itself: a plain list at module level.
# Every function below can see it. That is our "session state".
ledger = []


def add_achievement(title):
    """Write a new achievement into the ledger.

    Returns True if it was added, False if it was refused.
    """
    # Clean up the title, because pirates type with wet hands.
    title = title.strip()

    # An empty title is not a deed. It is just silence.
    if title == "":
        print("The ledger refuses to write down silence.")
        return False

    # Duplicate check: is this deed already in the ledger?
    # We compare in lowercase, so "Swabbed Wrong Deck" and
    # "swabbed wrong deck" count as the same shameful deed.
    for existing in ledger:
        if existing.lower() == title.lower():
            print(f"Nice try! '{title}' is already in the ledger. No double glory!")
            return False

    ledger.append(title)
    print(f"Achievement unlocked: {title}")
    return True


def show_achievements():
    """Print every achievement that is in the ledger."""
    print("--- The Captain's Ledger ---")

    if len(ledger) == 0:
        print("(empty - the captain has nothing to brag about)")
        return

    number = 1
    for title in ledger:
        print(f"  {number}. {title}")
        number += 1


def get_score():
    """Return the score: the number of achievements times the points."""
    return len(ledger) * POINTS_PER_ACHIEVEMENT


def reset_ledger():
    """Wipe the ledger clean for a brand-new adventure."""
    ledger.clear()
    print("The ledger was dunked in the sea. A fresh page awaits!")


def main():
    print("~~ PIRATE ACHIEVEMENT LEDGER ~~")
    print("Do something silly, get a title for it.")
    print()

    # Step 1: unlock three funny achievements.
    print("Step 1: Doing silly things on the ship...")
    add_achievement("Argued With A Parrot And Lost")
    add_achievement("Mistook The Kraken For A Big Octopus Pet")
    add_achievement("Used The Treasure Map Upside Down")
    print()

    # Step 2: try to unlock one achievement twice.
    print("Step 2: Trying to cheat the ledger...")
    add_achievement("Argued With A Parrot And Lost")
    print()

    # Step 3: show everything we earned.
    print("Step 3: Reading the ledger out loud...")
    show_achievements()
    print()

    # Step 4: show the score.
    print("Step 4: Counting the doubloons...")
    print(f"Score: {get_score()} doubloons")
    print()

    # Step 5: reset the ledger for a new adventure.
    print("Step 5: A new adventure begins!")
    reset_ledger()
    print()

    # Step 6: prove that the ledger is empty now.
    print("Step 6: Checking the ledger again...")
    show_achievements()
    print(f"Score: {get_score()} doubloons")
    print()

    print("Fair winds, sailor. Next time, try to do something even dumber!")


if __name__ == "__main__":
    main()
