# Product Requirements Document


## Problem

New programmers and casual players who enjoy classic text adventures have few small games thay can play and learn from. Text adventures
that already exist are either too big or not open-source. Someone who's learning how rooms, inventory, combat, and win conditions fit
together has nothing concrete to read, run, and modify. Players also get upset by games that crash on bad input or punish typos.

## Desired outcome

A short, replayable terminal game where the player explores a house, finds items, solves a riddle, fights a monster, and escapes.
It should feel responsive and atmospheric (clean screen, dramatic game-over text, a readable combat log) and should never crash 
on unexpected input. The code should stay simple enough that a beginner can follow it and add their own rooms, items, and monsters.

## Scope

[Which users, use cases, and features will this app cover?]
Users: Casual players of text games, and beginner Python programmers who want a codebase to learn from.
Use cases: 
- Explore rooms using typed commands
- Pick up, hold, and use items.
- Fight a monster in turn-based combat using weapons (or fists!) with the option to flee.
- Recover health with consumable items.
- Win by escaping the house by meeting the win condition.
- Lose by either falling through the trapdoor or dying in combat.
- Includes hidden items that only appear when the player "search"es the current room.
- Win condition must be met before player can successfully escape into the Garden.

Features:
- Room Navigation limited to real exits
- Searching for hidden items or rooms
- Turn-based combat with dice-based damage
- Terminal clears after every command in navigation, but not in combat so as to give the player a combat log. Clears after combat.



## Out of Scope

[What features is this app specifically avoiding?]

• Graphics, sound, or a graphical user interface.
• Multiple simultaneous monsters
• Spells beyond fireball, and any spell-learning system other than the statue's reward
• Blocking the use of a healing item at full health (wasting it is a deliberate resource-management choice)


## Requirements


### The product must

- Let the player move between rooms with "go [direction]", accepting only real exits and rejecting everything else with a clear message,
including a bare "go" and non-exit words such as "item".
- Track an inventory and let the player pick up the item in the current room with "get [item]", matching the name exactly and rejecting
a bare "get".
- Keep the key and the knife hidden until the player searches their rooms.
- Start combat when the player enters the monster's room, and run it turn by turn until the monster dies, the player dies, or the player
escapes.
- Reject invalid combat commands without advancing the round or giving the monster a free attack.
- Roll damage with dice notation (for example "1d6", "1d12", "4d6") and apply it correctly each round.
- Reset the player's damage each round so a previous hit never carries over.
- Provide fists (1d6) as a weapon the player always has.
- Move the player back to the previous room after a successful escape.
- Keep the Garden locked unless the player has the key and has defeated the monster.
- End the game with a win message when the player reaches the Garden with the key and the potion.
- End the game with a clear GAME OVER message on every death, including the trapdoor.
- Prevent healing from raising health above the maximum.
- Never crash on blank or malformed input.

### The product should

- Show current and maximum health on the exploration status screen.
- Clear the screen after each exploration command while leaving combat rounds on screen as a readable log.
- Print GAME OVER and death text one character at a time for dramatic effect.
- Provide a single-use medkit (2d8) and cookie (1d4) that heal the player, usable both while exploring and in combat. Using one in
combat costs the player's turn.
- Make the riddle answer case-insensitive and tolerant of extra spaces.
- Have the statue teach the player fireball (3d6) when the riddle is solved, and let the player cast it in combat.
- Announce when the monster is dead and the key and potion are held, and hint that more remains to be done if the monster is killed
first.
- List every available command, including the combat commands, in the instructions shown at the start.
- Write the escape outcomes as an explicit if / elif / else so exactly one of the three results runs.

### The product could

- Limit spells with a mana pool so fireball is not unlimited.
- Add more monsters, weapons, rooms, and spells.
- Allow a room to hold both an item and a monster.
- Show a "Press Enter to continue" pause after combat ends.
- Add flavor text, such as a different message for the locked door when the player has the potion but not the key.
