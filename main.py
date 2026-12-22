code = "419"
tries = 3

R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
B = "\033[96m"
RST = "\033[0m"

print(f"{B}--- DIAL0 ---{RST}")
print(f"{B}You are locked in a dark study with a 3-digit safe.{RST}")

while tries > 0:
  print(f"\n{B}Tries left: {tries}{RST}")
  action = input(f"{B}1. Look around  |  2. Enter code | 3.  Hint: {RST}")

  if action == "1":
    print(f"{B}Where do you want to look?{RST}")
    clue = input(f"{B}1. Notepad  | 2. Clock  | 3.  Drawers : {RST}")

    if clue == "1":
      print(f"{Y}You see a note on the desk: 'I am the greatest but left till last'{RST}")
    elif clue == "2":
      print(f"{Y}The time is 04:01{RST}")
    elif clue == "3":
      print(f"{Y}Only 1 drawer opens, but there are 2{RST}")

  elif action == "2":
    guess = input(f"{B}Enter 3-digit code: {RST}")
    if guess == code:
      print(f"{G}CLICK! The safe opens. You win!{RST}")
      break
    else:
      tries -= 1
      print(f"{R}BUZZ! Wrong code.{RST}")

  elif action == "3":
    print(f"{Y}Hint : Each clue is the digit then the placement in the sequence, each clue tells you 1 digit{RST}")

if tries == 0:
  print(f"{R}ALARM! Safe locked. Game over.{RST}")
