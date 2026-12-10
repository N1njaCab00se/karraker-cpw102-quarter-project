# Engineering Design Document


## Overview

This is a single-file Python program that runs in the terminal. The user (also known as the player) enters short commands, and the
program updates the game wowrld and prints the result.

Four major pieces:
- World Data: Dictionaries and lists that describe rooms, monsters, weapons, and spells.
- Player State: Current room, previous room, inventory, and health (both current and max)
- Exploration Loop: Main loop that shows the status screen, reads a command, and handles "go", "get", "search", and "use". After
each command, checks for a win, the riddle, the trapdoor, and monsters.
- Combat Loop: combat() takes over when the player enters a room containing a monster. It runs rounds until the monster dies, the player
dies, or the play flees, then hands control back to the exploration loop.

Data flows in one direction each turn: Terminal input is turned into a command and argument, the command changes player state or
world data, and the new state is printed back to the terminal. Combat reads the same player state and writes it back, so health and location carry over between the two loop.

## System Diagrams

---------------------------
You are in the Hall
Health : 40/40
Inventory : []
You see a key
---------------------------
>

## Technical Details


### Inputs

[What information will you take from the user? How will you take it (terminal, UI, file, ext)? What data types will you need to store user-entered information? ]

Input comes from the terminal through Python's built-in "input()".
- Exploration commands: One line of text such as "go east" or "get key" is lowercased and split with .split(" ", 1) into a list
[verb, argument] so item names can contain spaces.
- Combat commands: "use [weapon]", "cast [spell]", and "run" are lowercased and split into a list of words.
- Riddle answer: Free-text string compared against a list of accepted answers.

Data types used:
Rooms and exits - dictionary of dictionaries
Monsters, weapons, and spells - list or dictionary of dictionaries
Inventory and spellbook - list of strings
Health and max health - integers
Current and previous room - strings
Riddle solved flag - boolean

#### Handling bad inputs

[How will your app handle bad user inputs?] 

- Blank input: Exploration loop keeps asking until the player types something. Combat prints "Please type a command." and asks again.

- Unknown commands: Combat keeps asking in a validation loop, so invalid commands don't advance the round or gives the monster a free
attack.  In exploration, unknown verbs do nothing and the status screen is shown again.

- Missing arguments: "go", "get", "use", and "cast" with nothing after them are rejected by checking len(move) before reading "move[1]".
For example, a bare "get" prints "Get what?"

- Words that aren't exits: "go" accepts only "north", "south", "east", "west", and "down", so "go item" prints "You can't go that way!"
instead of crashing.

- Partial and hidden items: "get" requires an exact name match, so "get k" fails. Items in rooms that haven't been searched can't be
picked up, and the monster can't be picked up.

- Items that can't be used: In combat, "use" accepts only fists, weapons in the armory, and healing items, all of which must be in the
inventory (fists excepted). Outside combat, "use" on anything but a healing item prints a message.

- Locked exits: The Garden stays closed without the key and potion, and while the monster is still alive.

- Riddle answers: The reply is lowercased and trimmed before it is compared, so "Dork" and "dork" both work.

### Logic

[At a high level, describe the logic you will need to apply. What Python tools will you use to capture that logic? For loops, while loops, exceptions?] 

The program is built from a small set of Python tools:
- "while True" loops drive the exploration loop, the combat loop, and the inner validation loop that waits for a valid combat command.
Each exits with "break" or "sys.exit()".

- "if", "elif", and "else" chains dispatch commands. The escape roll uses an explicit chain so exactly one of its three outcomes runs.

- Dictionary lookups map exits to rooms and weapon, spell, and healing item names to dice strings.

- List membership tests ("in") check the inventory, spellbook, and hidden rooms.

- Random numbers ("randint") pick the monster and the escape roll. Dice rolls are done through the "dice" library.

- Validation instead of exceptions: input is checked before it is used, so no "try/except" is needed. The old bare except is gone
because damage is reset to zero each round and always a whole number.

- Global state and flags ("monster_defeated", "ready_shown", "answered") let combat and exploration share progress. A future refactor would pass state in and return results.

### Functions

[How will you break your flow of logic up into functions? Write some psuedo code for your `main()` function to show how your app will coordinate its duties.]

The current file is a script with a handful of functions. The proposed structure splits the remaining logic into functions and
coordinates them from "main()".

clear_screen() - Clear the terminal
slow_print(text, delay) - Print text, one character at a time
showInstructions() - Print command list at startup
showStatus() - Print room, health, inventory, and visible item
announce_exit_ready() - Print "way out is open" message once the win condition has been met
combat() - run the fight, including weapons, spells, healing items, and fleeing

def main():

    showInstructions()

    while True:
        showStatus()

        raw = input(">")
        clear_screen()
        verb, argument = parse_command(raw)

        if verb == "go":
            handle_go(argument)
        elif verb == "get":
            handle_get(argument)
        elif verb == "search":
            handle_search()
        elif verb == "use":
            handle_use(argument)
        else:
            print("That's not a valid command.")

        announce_exit_ready()

        if check_win():
            break
        if current_room == "Worship Room" and not riddle_answered:
            run_riddle()
        if check_trapdoor():
            break
        if room_has_monster(current_room):
            combat()
            announce_exit_ready()

main()

### Libraries

[How can you leverage external libraries to:

- take advantage of functionality already written and tested by others?
- improve the performance, user experience, or features in your application?

All apps should leverage libraries. ]

Libraries used:
- dice: Third-party (pip install dice) - rolls notations such as 2d8 and 1d12 so damage and healing values appear as visible strings
instead of math.
- random: Standard - Picks a random monster and rolls escape chance.
- time: Standard - "time.sleep()" paces the slow_print effect
- os: Standard - Runs the "clear" command to keep the terminal tidy during exploration
- sys - "sys.exit()" ends the game on death

The "dice" library is the main external dependency. It replaces hand-written dice logic and keeps weapon, monster, and spell definitions
as simple strings that are easy to edit.

### Output

[What exactly will you output to the user? Options could be:

- printing a report to the terminal at the end of a program
- repeatedly giving users updates on an iterative process
- creating a file based on user-entered data

If applicable, show an example output below:]

All output is printed to the terminal.
- Status screen: Reprinted after every exploration command so the player always sees the room, health, inventory, and any visible item.
- Command results: One or two lines describing what happened.
- Combat log: Each round prints the round number, both health totals, and the hits exchanged. Rounds stack on screen so the player can
scroll back through the fight.
- Endings: Victory, escape, and death messages. Deaths use the slow-print effect and finish with GAME OVER.

```
ROUND 1
Player Health: [30]
Monster Health: [15]
Type: RUN, USE [weapon or item], or CAST [spell]
use fists

=========================
You hit a orc for 4 damage!
A orc hits you for 6 damage!
=========================

ROUND 2
Player Health: [24]
Monster Health: [11]
Type: RUN, USE [weapon or item], or CAST [spell]
```