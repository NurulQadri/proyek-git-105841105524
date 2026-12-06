# kalkulator.py - Kalkulator interaktif


def tampilkan_menu():
    print("\n=== KALKULATOR ===")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih!")
            break
        else:
            print("Menu tidak dikenal")


if __name__ == "__main__":
    main()
