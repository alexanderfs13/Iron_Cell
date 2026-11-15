
player_gold = 0
player_move = 0
player_items = ''
player_hid_items = ''
gate_door1 = False

#look into creating a save and load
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


#used print('please press enter') look at changing later to make more seamless
#def chara_class(class_name):
    #-----------------------------starting gold and gear change looking to into other ways to achieve
    #print('What class are you?')
    #input(class_name).lower()
    #if class_name == 'thief':
   #     return 'Thief'
    #elif class_name == 'mage':
   #     return Mage
   # elif class_name == 'warrior':
   #     return 'Warrior'
    #else: return class_name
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
        print(f'Total moves: {player_move} Player gold: {player_gold} Player_items: {player_items} {player_hid_items} {gate_door1}')
        return exit()
    else: return direction(location)
#create more after directions now like rooms or areas
#compress and correct inputs
#run order
print("Welcome to Iron Cell!")
name = input('What is your name?: ')
#print(chara_class('Thief, Mage, Warrior')) -----------chara_class call removed until later added
print(f'Welcome {name}!')
print('Are you ready to go?')
input(ask('Yes, No, Quit'))
#Need it to start here used print('please press enter') look at changing later to make more seamless ln 13
#location = direction('North, South, East, West or Quit') #player_move inside of direction due to requiring a call from function

while True:     #game rules
    location = direction('North, South, East, West or Quit')#moved due to value being held outside of while true statement
    player_move += 1
    if location == 'west' and player_items == 'picklock':
        print('You see a table')

    if location == 'west' and player_items != 'picklock' :
        print('You see a picklock on the table.')
        input('Press enter to grab  the picklock')
        player_items = 'picklock'
        print('You grabbed the picklock.')


        # if location == 'north': ------- for later story building might use if player_move = 1 and location = 'north':
        #     print('You can picklock this gate')
        #     player_move += 1
        #     print('You unlocked the door!')
        #     print('You open the gate to a hallway with a single torch illuminating the hallway.')
        #     input('Press any key to grab torch')
        #     print('You continue down the hall.')
    if location == 'north' and player_items == 'picklock' and gate_door1 == False:
        print('You see a locked gate, and attempt to pick the lock.')
        input('Press enter to pick the lock')
        print('You successfully picked the lock!')
        gate_door1 = True
        print('You see a dimly lit hallway')
    elif location == 'north' and gate_door1 == True:
            print("A short hallway lit by a torch in a bracket on the west wall. A plate under it reads CASTLE GRIMMOOR DUNGEONS, with 'PRISONERS FED DAILY' scratched below and 'LIES' scratched below that. A dark archway lies east, and the hallway continues north.")

    if location == 'north' and player_items != 'picklock' :
        print('You see a locked gate.')


    if location == 'south' and player_hid_items != 'stone_gold':
        print('You see a wall of stone')
        print('You notice a loose stone')
        input('Press enter to attempt to remove the stone')#No will be added later to break the loop of being able to keep getting it as i want it to be once
        player_hid_items += 'stone_gold'
        player_gold += 5 #made it add gold once stone moved if statement may be needed to make it work with previous line
        print(f'You found 5 gold. Your gold is now {player_gold}.')
    elif location == 'south' and player_hid_items == 'stone_gold':         #Bug fix repeating due to stone_gold received and with if statement would follow with item check elif to prevent from continuing
        print('You see a wall of stone and one stone is on the ground')
    if location == 'east':
        print('You see a small window, too small to see anything.')

#if location =='north' :
#    print('You see a locked gate.')
#    direction("South, East, West")
#elif location == 'south': print('You see a wall of stone')
#elif location == 'east': print('You see shackles')

#else : direction('North, South, East, West')
#print(player_move)

#.lower() only needed in functions for this as it will convert in the function

#changes made loop for player movement and direction added player gold and finding gold
#tested using print player movement and gold
#loop continues until quit need lockpick to unlock door to continue movent past



                                #---------TO DO---------#

# NEXT: 1) IC-5 (torch + list for items) 4) Write start and end time
