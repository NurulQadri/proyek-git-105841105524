# kalkulator.py - Kalkulator interaktif


def tampilkan_menu():
    print("\n=== KALKULATOR ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("0. Keluar")


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: pembagian dengan nol"
    return a / b


def baca_angka(pesan):
    while True:
        teks = input(pesan).strip()
        try:
            return float(teks)
        except ValueError:
            print("Input harus berupa angka, coba lagi.")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Terima kasih!")
            break
        elif pilihan == "1":
            a = baca_angka("Angka pertama: ")
            b = baca_angka("Angka kedua: ")
            print("Hasil:", tambah(a, b))
        elif pilihan == "2":
            a = baca_angka("Angka pertama: ")
            b = baca_angka("Angka kedua: ")
            print("Hasil:", kurang(a, b))
        elif pilihan == "3":
            a = baca_angka("Angka pertama: ")
            b = baca_angka("Angka kedua: ")
            print("Hasil:", kali(a, b))
        elif pilihan == "4":
            a = baca_angka("Angka pertama: ")
            b = baca_angka("Angka kedua: ")
            print("Hasil:", bagi(a, b))
        else:
            print("Menu tidak dikenal")


if __name__ == "__main__":
    main()
