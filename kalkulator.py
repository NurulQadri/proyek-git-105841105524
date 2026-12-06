# kalkulator.py - Kalkulator interaktif

riwayat = []


def tampilkan_menu():
    print("\n=== KALKULATOR ===")
    print("1. Tambah")
    print("2. Kurang")
    print("3. Kali")
    print("4. Bagi")
    print("5. Riwayat")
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


def catat(operasi, a, b, hasil):
    riwayat.append(f"{a} {operasi} {b} = {hasil}")


def tampilkan_riwayat():
    if not riwayat:
        print("Riwayat masih kosong.")
        return
    for nomor, baris in enumerate(riwayat, start=1):
        print(f"{nomor}. {baris}")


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
            hasil = tambah(a, b)
            catat("+", a, b, hasil)
            print("Hasil:", hasil)
        elif pilihan == "2":
            a = baca_angka("Angka pertama: ")
            b = baca_angka("Angka kedua: ")
            hasil = kurang(a, b)
            catat("-", a, b, hasil)
            print("Hasil:", hasil)
        elif pilihan == "3":
            a = baca_angka("Angka pertama: ")
            b = baca_angka("Angka kedua: ")
            hasil = kali(a, b)
            catat("x", a, b, hasil)
            print("Hasil:", hasil)
        elif pilihan == "4":
            a = baca_angka("Angka pertama: ")
            b = baca_angka("Angka kedua: ")
            hasil = bagi(a, b)
            catat(":", a, b, hasil)
            print("Hasil:", hasil)
        elif pilihan == "5":
            tampilkan_riwayat()
        else:
            print("Menu tidak dikenal")


if __name__ == "__main__":
    main()
