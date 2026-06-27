"""
🎉 Birthday Wish Generator 🎉
Program ucapan ulang tahun interaktif dengan animasi looping di terminal.

Fitur:
- Efek ketik (typing animation)
- Countdown sebelum ucapan muncul
- Animasi kembang api ASCII
- Kue ulang tahun ASCII art
- Loop balon tiup (animasi sederhana)

Author: nizamzou223
"""

import time
import sys
import random
import os

# ====== KONFIGURASI WARNA TERMINAL (ANSI) ======
class Warna:
    MERAH = "\033[91m"
    HIJAU = "\033[92m"
    KUNING = "\033[93m"
    BIRU = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    RESET = "\033[0m"
    BOLD = "\033[1m"


WARNA_LIST = [Warna.MERAH, Warna.HIJAU, Warna.KUNING, Warna.BIRU, Warna.MAGENTA, Warna.CYAN]


def bersihkan_layar():
    """Membersihkan layar terminal (cross-platform)."""
    os.system("cls" if os.name == "nt" else "clear")


def efek_ketik(teks, delay=0.04, warna=Warna.CYAN):
    """Menampilkan teks dengan efek ketik huruf per huruf (looping per karakter)."""
    for huruf in teks:
        sys.stdout.write(warna + huruf + Warna.RESET)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def countdown(detik=3):
    """Animasi hitung mundur sebelum ucapan ditampilkan."""
    print(f"{Warna.KUNING}Menyiapkan kejutan dalam...{Warna.RESET}")
    for i in range(detik, 0, -1):
        print(f"{Warna.BOLD}{i}...{Warna.RESET}")
        time.sleep(0.7)
    print(f"{Warna.HIJAU}🎉 Siaaap! 🎉{Warna.RESET}\n")
    time.sleep(0.5)


def animasi_kembang_api(jumlah_loop=4):
    """Looping animasi kembang api sederhana di terminal."""
    simbol = ["*", "✦", "✧", ".", "+", "o"]
    for _ in range(jumlah_loop):
        baris = ""
        for _ in range(40):
            if random.random() < 0.2:
                warna = random.choice(WARNA_LIST)
                baris += warna + random.choice(simbol) + Warna.RESET
            else:
                baris += " "
        print(baris)
        time.sleep(0.2)


def kue_ulang_tahun(nama):
    """Menampilkan ASCII art kue ulang tahun beserta lilin."""
    kue = r"""
            _____
           |     |
        ___|     |___
       /  ~  ~  ~    \
      |  ~   ~    ~   |
      |________________|
      |                |
      |   Happy         |
      |   Birthday      |
      |________________|
    """
    print(f"{Warna.MAGENTA}{kue}{Warna.RESET}")


def animasi_lilin(jumlah_loop=6):
    """Looping animasi nyala lilin berkedip (perulangan sederhana)."""
    nyala = ["🕯️ ", "✨ "]
    for i in range(jumlah_loop):
        frame = nyala[i % 2] * 5
        sys.stdout.write(f"\r{frame}")
        sys.stdout.flush()
        time.sleep(0.4)
    print()


def tampilkan_ucapan(nama, pesan_tambahan=""):
    """Menyusun dan menampilkan ucapan ulang tahun lengkap."""
    bersihkan_layar()
    countdown(3)

    efek_ketik(f"🎂 Selamat Ulang Tahun, {nama}! 🎂", delay=0.05, warna=Warna.MAGENTA)
    time.sleep(0.3)

    print()
    kue_ulang_tahun(nama)
    animasi_lilin(6)

    print()
    efek_ketik(
        f"Semoga di umur barumu, {nama} makin sukses, sehat selalu, "
        f"dan semua impian segera tercapai. 🌟",
        delay=0.03,
        warna=Warna.CYAN,
    )

    if pesan_tambahan:
        time.sleep(0.3)
        efek_ketik(pesan_tambahan, delay=0.03, warna=Warna.KUNING)

    print()
    print(f"{Warna.BOLD}{Warna.HIJAU}🎈 Mari kita rayakan dengan kembang api! 🎈{Warna.RESET}\n")
    time.sleep(0.5)
    animasi_kembang_api(jumlah_loop=5)

    print(f"\n{Warna.BOLD}HAPPY BIRTHDAY, {nama.upper()}! 🎉🎂🎈{Warna.RESET}\n")


def menu_utama():
    """Menu interaktif utama program."""
    bersihkan_layar()
    print(f"{Warna.BOLD}{Warna.CYAN}=== 🎉 Birthday Wish Generator 🎉 ==={Warna.RESET}\n")

    nama = input("Masukkan nama yang berulang tahun: ").strip()
    if not nama:
        nama = "Teman"

    pesan_tambahan = input("Tambah pesan pribadi (boleh dikosongkan): ").strip()

    tampilkan_ucapan(nama, pesan_tambahan)

    ulang = input(f"\n{Warna.KUNING}Mau buat ucapan lagi untuk orang lain? (y/n): {Warna.RESET}").strip().lower()
    if ulang == "y":
        menu_utama()
    else:
        print(f"\n{Warna.HIJAU}Terima kasih sudah menggunakan Birthday Wish Generator! 👋{Warna.RESET}")


if __name__ == "__main__":
    try:
        menu_utama()
    except KeyboardInterrupt:
        print(f"\n\n{Warna.MERAH}Program dihentikan. Sampai jumpa! 👋{Warna.RESET}")
