import random
import main
def game():
    while True: 
        bentuk_goa = "|_|"
        goa_kosong = [bentuk_goa] * 5

        goa_aman = random.randint(1, 5)

        goa = goa_kosong.copy()
        goa[goa_aman - 1] = "[0_0]"

        goa_kosong = '   '.join(goa_kosong)
        goa = '   '.join(goa)
        
        # print(goa)
        # print(goa_aman)
        
        print(f'Perhatikan Goa Dibawah Ini Dengan Seksama\n\n{goa_kosong}\n')

        pilih_goa = int(input("Menurut Kamu Goa yang Aman Untuk Kamu Pilih [1] [2] [3] [4] [5]: "))

        while pilih_goa < 1 or pilih_goa > 5:
            pilih_goa = int(input("Pilihan Tidak Valid. Silahkan Pilih Goa yang Aman Untuk Kamu Pilih [1] [2] [3] [4] [5]: "))

        confrim_answer = input(f"Kamu Memilih Goa {pilih_goa}, Apakah Kamu Yakin? [yes/no]: ")

        if confrim_answer == "no": 
            pilih_goa = int(input("Silahkan Pilih Kembali Goa yang Kamu Inginkan [1] [2] [3] [4] [5]: "))
            if pilih_goa == goa_aman:
                print(f"\n{goa} \n\nSelamat! Kamu Memilih Goa {pilih_goa} dan Goa yang Aman Berada di {goa_aman} Sehingga Kamu Menemukan Harta Karun!")
            else:
                print(f"\n{goa} \n\nAduh! Ternyata Goa {pilih_goa} Berbahaya dan Kamu Terjebak di Dalamnya! Seharusnya Kamu Memilih Goa {goa_aman} yang Aman.")
        elif confrim_answer == "yes":
            if pilih_goa == goa_aman:
                print(f"\n{goa} \n\nSelamat! Kamu Memilih Goa {pilih_goa} dan Goa yang Aman Berada di {goa_aman} Sehingga Kamu Menemukan Harta Karun!")
            else:
                print(f"\n{goa} \n\nAduh! Ternyata Goa {pilih_goa} Berbahaya dan Kamu Terjebak di Dalamnya! Seharusnya Kamu Memilih Goa {goa_aman} yang Aman.")
        else:
            print("Pilihan tidak valid. Silahkan mulai ulang permainan.")
            exit()
        
        play_again = input("\nApakah Kamu Ingin Bermain Lagi? [yes/no]: ")
        if play_again == "no":
            main.menu()

if __name__ == '__game__':
    game()

