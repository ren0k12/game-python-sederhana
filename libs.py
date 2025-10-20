import socket
from time import sleep

PC_NAME = socket.gethostname()
def welcome_message():
    star = "*" * (len(PC_NAME) + 6)
    print(star)
    print(f"** {PC_NAME} **")
    print(star + "\n")
    
    user_name = input("Enter your name: ")
    while user_name == "":
        user_name = input("Name cannot be empty. Please enter your name: ")
        print(f"Hello, {user_name}! Let's start the game.")
    
def goodbye_message():
    print("\nTerima kasih sudah bermain! Sampai jumpa lagi.")
    sleep(1)
    print("Exiting the game...")
    sleep(1)
    print("3...")
    sleep(1)
    print("2...")
    sleep(1)
    print("1...")
    sleep(1)
    print("Goodbye!")
    
if __name__ == '__main__':
    welcome_message()
    goodbye_message()