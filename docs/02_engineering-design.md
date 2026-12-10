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

#### Handling bad inputs

[How will your app handle bad user inputs?] 

### Logic

[At a high level, describe the logic you will need to apply. What Python tools will you use to capture that logic? For loops, while loops, exceptions?] 

### Functions

[How will you break your flow of logic up into functions? Write some psuedo code for your `main()` function to show how your app will coordinate its duties.]

``` python
def main():
    """
    function calls go below here
    """
    pass

main()
```

### Libraries

[How can you leverage external libraries to:

- take advantage of functionality already written and tested by others?
- improve the performance, user experience, or features in your application?

All apps should leverage libraries. ]

### Output

[What exactly will you output to the user? Options could be:

- printing a report to the terminal at the end of a program
- repeatedly giving users updates on an iterative process
- creating a file based on user-entered data

If applicable, show an example output below:]

```

```