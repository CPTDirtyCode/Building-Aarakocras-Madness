# Pirate Achievement Ledger

> Do something stupid, get a title for it. The ledger remembers, until a new run begins.

Ahoy, matey! Every good pirate has done something dumb at sea. Argued with a parrot. Read the map upside down. Waved at a kraken. The Pirate Achievement Ledger writes all of it down, gives you points for it, and refuses to write the same deed twice.


## What This Project Does

This is a tiny achievement system for a pirate-themed game. It can:

- Add an achievement to the ledger
- Refuse duplicates (no double glory!)
- Show all unlocked achievements
- Give you a score based on how many you earned
- Reset the ledger for a new adventure

`main.py` runs a demo of all of this automatically. You do not need to type anything.

**Important:** achievements are stored only while the program is running. They are **not saved to disk**. Close the program and the captain forgets everything.

## What You Will Learn

- **Lists** - the ledger is a plain Python list
- **Functions** - four small functions, each with one job
- **Session state** - a module-level list that all functions can see, and that lives until the program ends
- **Duplicate checks** - looking through the list before adding something new
- **Simple scoring** - turning the number of achievements into points

## Why This Project Exists

Games love to remember what you did. Before you can build a big save system, you need to understand the small idea behind it: *a list that keeps data between function calls*.

This project is that idea, and nothing else. No classes, no files, no libraries. Just a list, four functions and a lot of pirate nonsense.

## Installation

You only need Python 3. There is nothing to install and no packages to download. The Python Standard Library is enough.

1. Download or clone this repository.
2. Open a terminal in the project folder.

## Usage

```
python main.py
```

(On some systems you may need `python3 main.py` instead.)

The four functions in `main.py`:

| Function | What it does |
|---|---|
| `add_achievement(title)` | Adds a title. Returns `True` if added, `False` if refused (duplicate or empty). |
| `show_achievements()` | Prints every achievement in the ledger. |
| `get_score()` | Returns the score (10 doubloons per achievement). |
| `reset_ledger()` | Empties the ledger for a new adventure. |

## Example Output

```
~~ PIRATE ACHIEVEMENT LEDGER ~~
Do something silly, get a title for it.

Step 1: Doing silly things on the ship...
Achievement unlocked: Argued With A Parrot And Lost
Achievement unlocked: Mistook The Kraken For A Big Octopus Pet
Achievement unlocked: Used The Treasure Map Upside Down

Step 2: Trying to cheat the ledger...
Nice try! 'Argued With A Parrot And Lost' is already in the ledger. No double glory!

Step 3: Reading the ledger out loud...
--- The Captain's Ledger ---
  1. Argued With A Parrot And Lost
  2. Mistook The Kraken For A Big Octopus Pet
  3. Used The Treasure Map Upside Down

Step 4: Counting the doubloons...
Score: 30 doubloons

Step 5: A new adventure begins!
The ledger was dunked in the sea. A fresh page awaits!

Step 6: Checking the ledger again...
--- The Captain's Ledger ---
(empty - the captain has nothing to brag about)
Score: 0 doubloons

Fair winds, sailor. Next time, try to do something even dumber!
```

## Lessons Learned

- A list at the top of the file is shared by every function. That is the simplest kind of "state".
- To change a list inside a function (`append`, `clear`), you do not need the `global` keyword. You only need it if you want to point the name at a brand new list.
- Check first, add second. The duplicate check must happen *before* `append`.
- Cleaning input (`strip`, `lower`) makes the duplicate check much friendlier.
- A score does not have to be stored. `len(ledger) * 10` is calculated fresh each time, so it can never be out of sync with the list.
- Functions that return `True` or `False` let the caller know what happened.

## Project Files

- `main.py` - the whole ledger and the demo
- `README.md` - this file

## Future Ideas

- Save the ledger to a file, so achievements survive a restart
- Give rare achievements more points than silly ones
- Add a description for each achievement
- Show the date when an achievement was earned

Happy sailing, and remember: if nobody writes down your heroic mistake, was it really heroic?
