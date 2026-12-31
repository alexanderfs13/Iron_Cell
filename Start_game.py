
player_gold = 0
player_move = 0
player_items = []
player_hid_items = []
gate_door1 = False

def ask(question):
    answer = input(question).lower() #made .lower() here as it gets stored in answer
    if answer == 'quit':
        print("Goodbye!")
        return exit()
    elif answer != 'yes':
        print('Just answer Yes when ready or Quit to end the adventure!')
        return ask(question)
    elif answer == 'yes':
        return 'Please press enter to continue'
    return None

# Direction ruleset
def direction(location):
    print('Where would you like to go?')
    answer = input('North, South, East, West, or Quit').lower()
    if answer == 'north':
        print('you went north')
        return 'north'
    elif answer == 'south':
        print('you went south')
        return 'south'
    elif answer == 'east':
        print('you went east')
        return 'east'
    elif answer == 'west':
        print('you went west')
        return 'west'
    elif answer == 'quit' :
        print('Goodbye!')
        if player_items:
            items_txt = []
            for items in player_items:
                items_txt.append(items.capitalize())
            player_inv = ", ".join(items_txt)
        else: player_inv = 'None'
        print(f'Total moves: {player_move} Player gold: {player_gold} Player inventory: {player_inv}')
        return exit()
    else: return direction(location)

## Main start-up

print("Welcome to Iron Cell!")
name = input('What is your name?: ')
print(f'Welcome {name}!')
print('Are you ready to go?')
input(ask('Yes, No, Quit'))

#Game Rules

while True:
    location = direction('North, South, East, West or Quit')
    player_move += 1
    if location == 'west' and  'picklock' in player_items and gate_door1 == False:
        print('You see a table')

    if location == 'west' and 'picklock' not in player_items and gate_door1 == False:
        print('You see a picklock on the table.')
        input('Press enter to grab  the picklock')
        player_items.append('picklock')
        print('You grabbed the picklock.')

    if location == 'north' and 'picklock' in player_items and gate_door1 == False:
        print('You see a locked gate, and attempt to pick the lock.')
        input('Press enter to pick the lock')
        print('You successfully picked the lock!')
        gate_door1 = True
        print('You see a dimly lit hallway past the gate')
    elif location == 'north' and gate_door1 == True:
            print("A short hallway lit by a torch in a bracket on the west wall. A dark archway lies east, and the hallway continues north.")
    if location == 'north' and 'picklock' not in player_items and gate_door1 == False:
        print('You see a locked gate.')

    if location == 'south' and 'stone_gold' not in player_hid_items and gate_door1 == False:
        print('You see a wall of stone')
        print('You notice a loose stone')
        input('Press enter to attempt to remove the stone')
        player_hid_items.append('stone_gold')
        player_gold += 5
        print(f'You found 5 gold. Your gold is now {player_gold}.')
    elif location == 'south' and 'stone_gold' in player_hid_items:
        print('You see a wall of stone and one stone is on the ground')
    if location == 'east' and gate_door1 == False:
        print('You see a small window, too small to see anything.')
    if location == 'west' and gate_door1 == True and 'torch' not in player_items:
        print("You see plate under a torch. With etching reading CASTLE GRIMMOOR DUNGEONS, with 'PRISONERS FED DAILY' scratched below and 'LIES' scratched below that.")
        input('Press enter to carry the torch')
        player_items.append('torch')
        print('You are carrying the torch and now can move through the hallway')
    elif location == 'west' and gate_door1 == True and 'torch' in player_items:
            print("You see plate under a torch. With etching reading CASTLE GRIMMOOR DUNGEONS, with 'PRISONERS FED DAILY' scratched below and 'LIES' scratched below that.")
                                #---------TO DO---------#


