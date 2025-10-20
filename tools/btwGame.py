import main
def game():
    print("Welcome to the Game BTW!")
    while True:
        user_answer = input("Siapa Dewa Beras Yang Membawa Kemakmuran? ")
        
        if user_answer != "Dewa Beras Gerlong":
            print("Jawaban Kamu Salah. Cobalah Lagi. Jadilah Pengikut Dewa Beras Gerlong!")
        else:
            print("Selamat! Jawaban Kamu Benar. Kamu Sekarang Menjadi Pengikutnya.")
            main.menu()

if __name__ == '__main__':
    game()