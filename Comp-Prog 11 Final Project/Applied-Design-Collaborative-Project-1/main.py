import random
import sys
from time import sleep

print("---A Crime Story - The Game---\n")

def get_code():
  codes = ["000",
          "001",
          "002",
          "003",
          "004",
          "011",
          "025",
          "029",
          "026",
          "035",
          "032",
          "033",
          "088",
          "033",
          "089",
          "090",
          "091",
          "050",
          "051",
          "054",
          "055",
          "091",
          "092",
          "123",
          "322",
          "251",
          "252",
          "253",
          "255",
          "234",
          "213",
          "250",
          "221",
          "222",
          "223",
          "224",
          "225",
          "226",
          "227",
          "228",
          ]
  return random.choice(codes)

def rps():
  print("\nThere's a guard infront of the vault! Beat him in a game of Rock Paper Scissors to enter or he will call the cops!")
  play = True
  win = False
  while play:
    while True:
      print("""Choose one of the options:\n
    -Rock\n
    -Paper\n
    -Scissors\n
    """)
      
      user_choice = input("Choose an option: ")

      if user_choice.upper() in ["ROCK", "PAPER", "SCISSORS"]:
        break
      else:
        print("\nPlease choose one of the displayed options.")
        
    choices = ["Rock", "Paper", "Scissors"]
    opp_choice = random.choice(choices)

    print(f"The guard chooses {opp_choice}!")

    if opp_choice.upper() == user_choice.upper():
      text = print('Tie!')
      play = True
      win = 'tie'
      
    elif opp_choice == "Rock" and user_choice.upper() in ["S", "SCISSORS"]:
      text = print('Rock beats scissors, the guard wins!')
      win = False
    elif opp_choice == 'Scissors' and user_choice.upper() in ['P', "PAPER"]:
      text = print('Scissors beats paper! The guard wins!')
      win = False
      
    elif opp_choice == 'Paper' and user_choice.upper() in ['R', "ROCK"]:
      text = print('Paper beats rock, the guard win!')
      win = False
      
    else:
      text = print('You win!\n')
      win = True
    
    if win == False:
      print("\nThe guard has called the police! You are being sent to prison.")
      play = False
      prison_game()
      sys.exit()
      
    elif win == 'tie':
      print("\n")
      play = True
      
    else:
      play = False
      break
  
  return text
  
def check(code, guesses, guess):
  status = ""
  matches = 0
  
  for number in code:
    if number in guesses:
      status += number
    else:
      status += "*"
      
    if number == guess:
      matches += 1

  if matches > 1:
    print("\nYes! The code contains ",matches, "'" + guess + "'" +"s")
  elif matches == 1:
    print("\nYes! The code contains the number '" + guess + "'")
  else:
    print("\nNo. The code does not contain the number '" + guess + "'")
  return status

def guess_code():
  
  code = get_code()
  guesses = []
  guessed = False
  print("\nGuess the code for the door!")
  print("The code contains",len(code),"digits.")
  while not guessed:
    text = "please enter 1 number or a {} digit code: ".format(len(code))
    guess = input(text)
    guess = guess.upper()
    if guess in guesses:
      print("You already guessed '" + guess + ".'")
    elif len(guess) == len(code):
      guesses.append(guess)
      if guess == code:
        guessed = True
      else:
        print("That is incorrect.")
    elif len(guess) == 1:
      guesses.append(guess)
      result = check(code, guesses, guess)
      if result == code:
        guessed = True
      else:
        print(result)
    else:
      print("Invalid input")
    if len(guesses) == 7:
      guessed = True
      print("\nYou have taken too long, the gurards have caught you.")
      replay()
      sys.exit()
    if guessed == True:
      print("\nYes! The code is", code +"! You can now leave the prison!")
      replay()
      
def msg(room):
  if room["msg"] == "":
    return "\nYou have now entered the " + room["name"] + ". "
  else:
    return room["msg"]

def janitor_msg():
  opt = random.randint(1,4)
  if opt == 1:
    sleep(1.75)
    text = print("\nJanitor: Howdy!\n"+ "You: Uhhh hi?\n")
  elif opt == 2:
    sleep(1.75)
    text = print("\nJanitor: How are you buddy?\n"+ "You: good... I guess??\n")
  elif opt == 3:
    sleep(1.75)
    text = print("\nJanitor: Nice weather today!\n"+ "You: yeah it is!\n")
  elif opt == 4:
    sleep(2)
    text = print("\nJanitor: Up to something suspicious I see!\n"+ "You: You bet!\n")
  return text

def warden_msg():
  wOpt = random.randint(1,3)
  if wOpt == 1:
    sleep(2.5)
    Wtext = print("\nWarden: 'HEY, you're not supposed to be here!\n" + "You: 'Im just trying to get out of here Mr. Warden.'\n" + "Warden: 'WHAT!?''")
  elif wOpt == 2:
    sleep(2)
    Wtext = print("\nWarden: 'Trying to break out?'\n" + "You: 'Yupp'\n")
  elif wOpt == 3:
    sleep(2.2)
    Wtext = print("\nWarden: 'How did you even get here?'\n" + "You: 'Magic!'\n" + "Warden: 'Get back!'\n")
  return Wtext
      
  
def get_choice(room, dir):
  if dir.upper() == "N":
    choice = 0
  elif dir.upper() == "E":
    choice = 1
  elif dir.upper() == "S":
    choice = 2
  elif dir.upper() == "W":
    choice = 3
  else:
    return -1

  if room["directions"][choice] == 0:
    return 4
  else:
    return choice
  
def replay():
  reLoop = True
  while reLoop:
    restart = input("\nWould you like to play again? ")
    if restart.lower() in ["no", "nope", "noo", "n", "na", "no thanks", "no way", "nah"]:
      print("\nThank you for playing!")
      sys.exit()
      break
    elif restart.lower() in ["yes", "yee", "y", "yeah", "sure", "yup"]:
      print("\n")
      main()
      break
    else:
      print("\n-Please enter a valid input (y/n): ")
      reLoop = True

def prison_game():
  dirs = (0, 0, 0, 0) #N, E, S, W
  
  jail_cell = {"name": "Jail Cell", "directions": dirs, "msg": ""}
  hallway = {"name": "Hallway", "directions": dirs, "msg": ""}
  empty_cell = {"name": "Empty Jail Cell", "directions": dirs, "msg": ""}
  cafeteria = {"name": "Cafeteria", "directions": dirs, "msg": ""}
  kitchen = {"name": "Kitchen", "directions": dirs, "msg": ""}
  yard = {"name": "Yard", "directions": dirs, "msg": ""}
  exit = {"name": "Exit", "directions": dirs, "msg": ""}
  security = {"name": "Security Room", "directions": dirs, "msg": ""}
  warden_room = {"name": "Warden's Room", "directions": dirs, "msg": ""}
  
  jail_cell["directions"] = (0, 0, 0, hallway)
  hallway["directions"] = (security, jail_cell , cafeteria, empty_cell)
  empty_cell["directions"] = (0, hallway, 0, 0)
  cafeteria["directions"] = (hallway,  kitchen, 0, yard)
  kitchen["directions"] = (0, 0, 0, cafeteria)
  yard["directions"] = (0, cafeteria, exit, 0)
  exit["directions"] = (yard, 0, 0, 0)
  security["directions"] = (0, 0, hallway, warden_room)
  warden_room["directions"] = (0, security, 0, 0)

  rooms = [jail_cell, hallway, empty_cell, cafeteria, kitchen, yard, exit, security]
  roomWithCard = random.choice(rooms)
  cardFound = False
  room = jail_cell
  sleep(2)
  print("\n--> A few days later...")
  sleep(2)
  print("\nEveryone is sleeping, it is time to break out of prison!\nFind the lost key card.")
  sleep(1)
  while True:
    if cardFound and room["name"] == "Exit":
      print("\nYou have found the key card and made it to the exit!")
      guess_code()
      break

    elif not cardFound and room["name"] == roomWithCard["name"] and roomWithCard["name"] == "Exit":
      print(msg(room)+ "There's the key card! Pick it up!")
      while True:
        pickUp = input("Press 'x' to pick up the key card: ")
        if pickUp.upper() == 'X':
          cardFound = True
          guess_code()
          break
        else:
          print("\nPlease press 'x'.")
    elif not cardFound and room["name"] == roomWithCard["name"]:
      print(msg(room)+ "There's the key card! Pick it up and go to the exit.")
      while True:
        pickUp = input("Press 'x' to pick up the key card: ")
        if pickUp.upper() == 'X':
          cardFound = True
          print("\nGreat! Go to the exit!")
          break
        else:
          print("\nPlease press 'x'.")
          
      room["msg"] = ("\nYou are now back in the " +room["name"] +". You already found the key card! Go to the exit.")

    elif room["name"] == "Warden's Room":
      print(msg(room))
      warden_msg()
      prison_game()
    else:
      print(msg(room))
      room["msg"] = "\nYou are back in the " +room["name"] +"!"

    stuck = True
    while stuck:
      dir = input("Which direction would you like to go? (N, E, S, W): ")
      choice = get_choice(room, dir)
      if choice == -1:
        print("\nPlease enter N, E, S, or W.")
      elif choice == 4:
        print("\nYou cannot go in that direction.")
      else:
        room = room["directions"][choice]
        stuck = False

def main():
  dirs = (0, 0, 0, 0)
  entrance = {"name": "Entrance", "directions": dirs, "msg": ""}
  secuirty_check = {"name": "Security Check", "directions": dirs, "msg": ""}
  offices = {"name": "Offices", "directions": dirs, "msg": ""}
  janitor = {"name": "Janitor's Closet", "directions": dirs, "msg": ""}
  secuirty_check2 = {"name": "Second Security Check", "directions": dirs, "msg": ""}
  hallway = {"name": "Hallway", "directions": dirs, "msg": ""}
  vault = {"name": "Vault", "directions": dirs, "msg": ""}
  
  entrance["directions"] = (0, 0, secuirty_check, 0)
  secuirty_check["directions"] = (entrance, 0, offices, 0)
  offices["directions"] = (secuirty_check, janitor, 0, secuirty_check2)
  janitor["directions"] = (0, 0, 0, offices)
  secuirty_check2["directions"] = (0, offices, hallway, 0)
  hallway["directions"] = (secuirty_check2, 0, vault, 0)
  vault["directions"] = (hallway, 0, 0, 0)

  vaultRobbed = False
  room = entrance
  print("The bank is closed. Break into the vault without getting caught!")
  sleep(1)
  while True:
    if vaultRobbed and room["name"] == "Entrance":
      print("\nYou have robbed the bank and made it to the entrance!")
      sleep(2)
      print("\nOh no, the police have arrived. You are now being arrested!")
      prison_game()
      break
    elif not vaultRobbed and room["name"] == "Vault":
      rps()
      print(msg(room)+ "You are now in the vault! Steal everything and make it back to the entrance.")
      while True:
        steal = input("Press 'x' to steal the valubles: ")
        if steal.upper() == 'X':
          vaultRobbed = True
          print("\nGreat! Go back to the entrance.")
          break
        else:
          print("\nPlease press 'x'.")

      room["msg"] = ("\nYou are now back in the " +room["name"] +". You already robbed the bank! Go to the entrance.")
    elif room["name"] == "Janitor's Closet":
      print(msg(room))
      janitor_msg()
      sleep(1)
       
    else:
      print(msg(room))
      room["msg"] = "\nYou are back in the " +room["name"] +"!"

    stuck = True
    while stuck:
      dir = input("Which direction would you like to go? (N, E, S, W): ")
      choice = get_choice(room, dir)
      if choice == -1:
        print("\nPlease enter N, E, S, or W.")
      elif choice == 4:
        print("\nYou cannot go in that direction.")
      else:
        room = room["directions"][choice]
        stuck = False
main()