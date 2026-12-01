import Game1
import Game2
import Game3
import Game4
import Game5
import Game6
import Game7
import Game8
import test

# Одно место, откуда берутся и надписи в меню, и вызовы игр:
# так номер в меню не может разойтись с тем, что запускается.
MENU = [
    ("Run Test Module", test.run),
    ("Guess the number", Game1.run),
    ("Cows game", Game2.run),
    ("Tic Tac Toe", Game3.run),
    ("Rock Paper Scissors", Game4.run),
    ("Quiz", Game5.run),
    ("Password generator", Game6.run),
    ("Number generators", Game7.run),
    ("Caesar cipher", Game8.run),
]
EXIT_NUMBER = len(MENU) + 1


def print_menu():
    print("\n============================")
    print("Menu options\n")
    for number, (title, _) in enumerate(MENU, start=1):
        print(f"{number}. {title}")
    print(f"{EXIT_NUMBER}. Exit")
    print("============================\n")


def main():
    print("Hello! Welcome to Chinazes Tools!")

    while True:
        print_menu()
        user_choice = input("Select a menu option number: ").strip()
        print()

        if user_choice == str(EXIT_NUMBER):
            print("Bye!")
            break
        if user_choice.isdigit() and 1 <= int(user_choice) <= len(MENU):
            MENU[int(user_choice) - 1][1]()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
