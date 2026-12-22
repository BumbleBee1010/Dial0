import time
from pyscript import window


def slow_print(text, delay=0.03):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


R = "\033[91m"
G = "\033[92m"
Y = "\033[93m"
B = "\033[96m"
RST = "\033[0m"

while True:
    slow_print(f"\n{B}--- DIAL0 ---{RST}")
    slow_print(f"{B}You are locked in a dark study with a 3-digit safe.{RST}")

    while True:
        diff = input(f"\n{B}Select difficulty - 1. Easy  |  2. Medium  |  3. Hard: {RST}")
        if diff == "1":
            code = "258"
            tries = 5
            clues = {
                "1": "The notepad says: 'First digit is 2.'",
                "2": "A sticky note on the clock reads: 'Middle digit is 5.'",
                "3": "Inside the drawer is a card: 'Last digit is 8.'"
            }
            hint = "Hint: Each object directly tells you one digit in order."
            break
        elif diff == "2":
            code = "419"
            tries = 3
            clues = {
                "1": "You see a note on the desk: 'I am the greatest but left till last'",
                "2": "The time is 04:01",
                "3": "Only 1 drawer opens, but there are 2"
            }
            hint = "Hint: Each clue is the digit then the placement in the sequence, each clue tells you 1 digit."
            break
        elif diff == "3":
            code = "736"
            tries = 2
            clues = {
                "1": "A torn page reads: 'Weeks in a year minus forty-five.'",
                "2": "The clock is broken, showing 03:33.",
                "3": "Six empty folders sit in the top drawer, nothing in the rest."
            }
            hint = "Hint: Solve the riddle on the notepad for the 1st digit; the others represent the 2nd and 3rd."
            break
        else:
            print(f"{R}Invalid choice. Please type 1, 2, or 3.{RST}")

    while tries > 0:
        slow_print(f"\n{B}Tries left: {tries}{RST}")
        action = input(f"{B}1. Look around  |  2. Enter code  |  3. Hint: {RST}")

        if action == "1":
            while True:
                clue = input(f"\n{B}1. Notepad  |  2. Clock  |  3. Drawers  |  4. Exit: {RST}")
                if clue in clues:
                    print(f"{Y}{clues[clue]}{RST}")
                elif clue == "4":
                    break
                else:
                    print(f"{R}Invalid option.{RST}")

        elif action == "2":
            guess = input(f"{B}Enter 3-digit code: {RST}")

            if guess == "0":
                slow_print(f"{G}WAIT... YOU DIALED 0.{RST}", 0.05)
                time.sleep(0.5)
                window.triggerSecretEnding()
                break
            elif guess == code:
                slow_print(f"{G}CLICK! The safe opens. You win! Have you found 0 yet?{RST}")
                break
            else:
                tries -= 1
                slow_print(f"{R}BUZZ! Wrong code.{RST}")

        elif action == "3":
            print(f"{Y}{hint}{RST}")

    if tries == 0:
        slow_print(f"{R}ALARM! Safe locked. Game over.{RST}")

    again = input(f"\n{B}Play again? 1. Yes  |  2. No: {RST}")
    if again != "1":
        slow_print(f"{B}Thanks for playing!{RST}")
        break
