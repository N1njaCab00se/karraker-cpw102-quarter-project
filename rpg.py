#!/usr/bin/python3
from random import randint
import dice
import sys
import os
import time

bestiary = [{'name' : 'goblin', 'health' : 10, 'damage' : '1d6'},
            {'name' : 'orc', 'health' : 15, 'damage' : '1d8'},
            {'name' : 'ogre', 'health' : 20, 'damage' : '2d8'}]
armory = {'knife': {'damage': '1d12'},
          'fists': {'damage': '1d6'}}
spell_lookup = {'fireball': {'damage': '3d6'}}
player_health = 40
max_health = 40
monster_defeated = False
ready_shown = False
healing_items = {'medkit': '3d8', 'cookie': '1d8'}
spellbook = []

def combat():
    monster_ID= randint(0,2)

    global player_health, inventory, armory, bestiary, currentRoom, monster_defeated
    round = 1
    monster_health = bestiary[monster_ID]['health']   
    print(f"A ferocious {bestiary[monster_ID]['name']} approaches! COMBAT HAS BEGUN!\n")
    while True:
        print(f"ROUND {round}")
        player_damage = 0
        print("Player Health: [" + str(player_health) + "/" + str(max_health) + "]")
        print("Monster Health: [" + str(monster_health) + "]")

        while True:
            print("Type: RUN, USE fists or [weapon or item] OR cast [spell]")
            move = input().lower().split() # converts move into a lower-case list to deal with each item in list separately

            if len(move) == 0:
                print(f"Please type a command.")
            elif move[0] == 'run':
                break
            elif move[0] == 'use' and len(move) > 1:
                if move[1] == 'fists' or (move[1] in inventory and (move[1] in armory or move[1] in healing_items)):
                    break
                print(f"You can't use {move[1]}!")
            elif move[0] == 'cast' and len(move) > 1:
                if move[1] in spellbook:
                    break
                print(f"You don't know the {move[1]} spell!")
            else:
                print(f"Not a valid command.")
        monster_damage = sum(dice.roll(bestiary[monster_ID]['damage']))
        print("\n=========================")

        if move[0] == 'use': #
            if move[1] in healing_items:
                healing = sum(dice.roll(healing_items[move[1]]))
                player_health = min(player_health + healing, max_health)
                inventory.remove(move[1])
                print(f"You consume the {move[1]} and restore {healing} health. Current health: {player_health}/{max_health}.")
            elif move[1] == 'fists' or move[1] in inventory:
                player_damage = sum(dice.roll(armory[move[1]]['damage']))
                print(f"You attack the {bestiary[monster_ID]['name']} for {player_damage} damage!")
            else:
                print(f"You can't use {move[1]}!")

        if move[0] == 'cast': #
            if move[1] in spellbook: # checks if spell is in your spellbook
                if move[1].lower() == 'fireball':
                    player_damage = sum(dice.roll(spell_lookup[move[1]]['damage']))
                    print(f"Summoning eldritch forces, you scorch the {bestiary[monster_ID]['name']} for {player_damage} damage!")
            if move[1] not in spellbook:
                print(f"You don't know the {move[1]} spell!")

        if move[0] == 'run': #
            escape_chance= randint(1,10) #+ player_speed # if I set this variable later, here's where it would work

            if escape_chance >= 10:
                print("You make a flawless escape!")
                currentRoom = previousRoom
                break
            elif escape_chance >= 5:
                print("You expose your back as you turn and flee- the monster takes advantage.")
                print(f"The {bestiary[monster_ID]['name']} hits you for {monster_damage} damage!")
                player_health -= int(monster_damage)
                if player_health >= 1:
                    print("You managed to escape.")
                    currentRoom = previousRoom
                    break
                else:
                    slow_print("You have been slain.")
                    slow_print("\nGAME OVER", 0.15)
                    sys.exit()
            else:
                print("The monster out-maneuvers you and attacks! You do not escape.")

        try:
            monster_health -= int(player_damage)
        except:
            pass
        if monster_health <= 0:
            print(f"The {bestiary[monster_ID]['name']} lies dead. You are victorious!\n")
            del rooms[currentRoom]['item']
            monster_defeated = True
            if 'key' in inventory and 'potion' not in inventory:
                print("You feel as if there's more to be done before you make a daring escape...")
            break

        print(f"The {bestiary[monster_ID]['name']} hits you for {monster_damage} damage!")
        print ("=========================\n")
        round += 1
        player_health -= int(monster_damage)

        if player_health <= 0:
            slow_print("You have been vanquished! You are dead.")
            slow_print("\nGAME OVER", 0.15)
            sys.exit()

def clear_screen():
   os.system('cls' if os.name == 'nt' else 'clear')

def slow_print(text, delay=0.07):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def announce_exit_ready():
    global ready_shown
    if monster_defeated and 'key' in inventory and 'potion' in inventory and not ready_shown:
        slow_print("The house is quiet. You think you have everything you need to escape.")
        ready_shown = True

def showInstructions():
  #print a main menu and the commands
  print('''

House Escape RPG!
========
Commands:
  go [north, south, east, west OR down]
  get [item]
  use [item]
  search
Combat:
  run
  use [fists or weapon OR item]
  cast [spell]
''')

def showStatus():
  #print the player's current status
  print('---------------------------')
  print('You are in the ' + currentRoom)
  print(f"Health: [{player_health}/{max_health}]")
  #print the current inventory
  print('Inventory : ' + str(inventory))
  #print an item if there is one
  if "item" in rooms[currentRoom] and currentRoom not in hidden_rooms:
    print('You see a ' + rooms[currentRoom]['item'])
  print("---------------------------")

#an inventory, which is initially empty
inventory = []

hidden_rooms = ['Hall', 'Worship Room']

answered = False

# A dictionary linking a room to other rooms
rooms = {

            'Hall' : {
                  'south' : 'Kitchen',
                  'east'  : 'Dining Room',
                  'item'  : 'knife',
                  'west'  : 'Worship Room',
                },
            'Worship Room': {
                  'east'  : 'Hall',
                  'item'  : 'key',
                },
            'Bedroom': {
                  'west' : 'Dining Room',
                  'item' : 'monster',
                },
            'Kitchen' : {
                  'north' : 'Hall',
                  'item'  : 'medkit',
                },
            'Dining Room' : {
                  'west' : 'Hall',
                  'south': 'Garden',
                  'item' : 'potion',
                  'north' : 'Pantry',
                  'east' : 'Bedroom',
               },
            'Garden' : {
                  'north' : 'Dining Room'
               },
            'Pantry' : {
                  'south' : 'Dining Room',
                  'item' : 'cookie',
            },
            "Traproom" : {}
         }

#start the player in the Hall
currentRoom = 'Hall'
#track player's previous room
previousRoom = 'Hall'

showInstructions()

#loop forever
while True:

  showStatus()

  #get the player's next 'move'
  #.split() breaks it up into an list array
  #eg typing 'go east' would give the list:
  #['go','east']
  move = ''
  while move == '':
    move = input('>')

    clear_screen()

  # split allows an items to have a space on them
  # get golden key is returned ["get", "golden key"]          
  move = move.lower().split(" ", 1)

  #if they type 'go' first
  if move[0] == 'go':
    #check that they are allowed wherever they want to go
    if len(move) > 1 and move[1] in ['north', 'south', 'east', 'west', 'down'] and move[1] in rooms[currentRoom]:
       if rooms[currentRoom][move[1]] == 'Garden' and 'key' not in inventory:
          print("The door is locked. You need a key to enter the garden.")
       elif rooms[currentRoom][move[1]] == 'Garden' and not (monster_defeated and 'potion' in inventory):
          print("A shiver runs down your back as you approach the door. You hear a growl from the east.")
          print("You feel as if there's more to be done before you make a daring escape...")
       else:
         previousRoom = currentRoom
      #set the current room to the new room
         currentRoom = rooms[currentRoom][move[1]]
    #there is no door (link) to the new room
    else:
        print('You can\'t go that way!')

  if move[0] == "search":
      if currentRoom == "Bedroom":
          print("You find a trapdoor!")
          rooms["Bedroom"]["down"]= "Traproom"
          # adding "down":"Traproom" to the Bedroom dictionary
      elif currentRoom in hidden_rooms and "item" in rooms[currentRoom]:
          hidden_rooms.remove(currentRoom)
          print(f"You look around and find a {rooms[currentRoom]['item']}!")
      else:
          print("You don't find anything")

  #if they type 'get' first
  if move[0] == 'get' :
    if len(move) < 2:
      print("Get what?")
    #if the room contains an item, and the item is the one they want to get
    elif "item" in rooms[currentRoom] and currentRoom not in hidden_rooms and move[1] == rooms[currentRoom]['item'] and move[1] != 'monster':
      #add the item to their inventory
      inventory += [move[1]]
      #display a helpful message
      print(move[1] + ' got!')
      #delete the item from the room
      del rooms[currentRoom]['item']
    #otherwise, if the item isn't there to get
    else:
      #tell them they can't get it
      print('Can\'t get ' + move[1] + '!')

  if move[0] == 'use' and len(move) > 1:
    if move[1] in healing_items and move[1] in inventory:
            healing = sum(dice.roll(healing_items[move[1]]))
            player_health = min(player_health + healing, max_health)
            inventory.remove(move[1])
            print(f"You consume the {move[1]} and restore {healing} health. Current health: {player_health}/{max_health}.")
    else:
            print(f"You can't use {move[1]}!")
  announce_exit_ready()
  ## Define how a player can win
  if currentRoom == 'Garden' and 'key' in inventory and 'potion' in inventory:
    slow_print('You escaped the house with the golden key and magic potion.')
    slow_print("\nYOU WIN!", 0.15)
    break

# Worship Room Riddle
  if currentRoom == 'Worship Room' and answered == False:
      answer=["a dorc", "a dork", "dorc", "dork"]
      print('As you enter, a statue on the opposite side of the room speaks.')
      print('\"Your mother is an orc. Your father is a dwarf. What are you?\"')
      reply=input(">").lower().strip()
      if reply in answer:
          print("\"HAH! Your words, not mine. Here, take this since you amused me.\"")
          spellbook.append('fireball')
          print("The statue\'s eyes glow a dim orange. Knowledge floods your mind.")
          slow_print("You have learned the spell: Fireball!")
          answered = True
      else:
          print("\"No, that's not it. Now leave this room, only return when you have the answer.\"")
          currentRoom = previousRoom

## If a player falls through the trapdoor
  if currentRoom == 'Traproom':
      slow_print('You have fallen through a trapdoor! As you get up from the fall, you hear the hatch above shut, followed by a heavy clunk. Your fate is sealed.')
      slow_print("\nGAME OVER", 0.15)
      break

  ## If a player enters a room with a monster
  elif 'item' in rooms[currentRoom] and 'monster' in rooms[currentRoom]['item']:
    combat()
    announce_exit_ready()