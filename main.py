from libs import welcome_message, goodbye_message
from games import myGame
from tools import btwGame

def menu():
    user_option = int(input(f'\nMenu Program: \n[1] Game Goa \n[2] Game BTW \n[3] Exit Game \nPilih Menu yang Ingin Kamu Mainkan: '))
    if user_option == 1:
        myGame.game()
    elif user_option == 2:
        btwGame.game()
    elif user_option == 3:
        goodbye_message()
    else:
        print("Invalid option selected. Please restart the program and choose a valid option.")

def main():
    welcome_message()
    menu()

if __name__ == '__main__':
    main()