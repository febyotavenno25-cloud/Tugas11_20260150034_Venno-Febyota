
# PROGRAM ANALISIS ULASAN PENGGUNA APLIKASI

# DATABASE ULASAN
database_ulasan = []

# SET KATA POSITIF DAN NEGATIF
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}


# FITUR 1: INPUT DAN VALIDASI ULASAN
def input_ulasan():
    print("\n=== INPUT ULASAN ===")

    ulasan = input("Masukkan ulasan: ")

    # Cleaning teks
    ulasan = ulasan.strip().lower()
    ulasan = ulasan.replace("!", "")
    ulasan = ulasan.replace("?", "")
    ulasan = ulasan.replace(".", "")
    ulasan = ulasan.replace(",", "")

    # Validasi ulasan
    if not ulasan:
        print("Error: Ulasan tidak boleh kosong!")
        return

    # Simpan ulasan
    database_ulasan.append(ulasan)

    print("Ulasan berhasil disimpan!")
    print("Hasil cleaning:", ulasan)


# FITUR 2: ANALISIS SENTIMEN
def analisis_sentimen():
    print("\n=== ANALISIS SENTIMEN ===")

    if not database_ulasan:
        print("Belum ada ulasan yang tersimpan!")
        return

    for ulasan in database_ulasan:
        skor_positif = 0
        skor_negatif = 0

        daftar_kata = ulasan.split()

        for kata in daftar_kata:
            if kata in kata_positif:
                skor_positif += 1
            elif kata in kata_negatif:
                skor_negatif += 1

        print("\nUlasan:", ulasan)
        print("Skor Positif:", skor_positif)
        print("Skor Negatif:", skor_negatif)

        if skor_positif > skor_negatif:
            print("Ulasan cenderung POSITIF")
        elif skor_negatif > skor_positif:
            print("Ulasan cenderung NEGATIF")
        else:
            print("Ulasan memiliki sentimen NETRAL")


# FITUR 3: KATA PALING SERING MUNCUL
def frekuensi_kata():
    print("\n=== FREKUENSI KATA ===")

    if not database_ulasan:
        print("Belum ada ulasan yang tersimpan!")
        return

    gabungan_ulasan = " ".join(database_ulasan)

    daftar_kata = gabungan_ulasan.split()

    frekuensi = {}

    for kata in daftar_kata:
        if kata in frekuensi:
            frekuensi[kata] += 1
        else:
            frekuensi[kata] = 1

    hasil_urut = sorted(
        frekuensi.items(),
        key=lambda x: x[1],
        reverse=True
    )

    print("Top 3 Kata Terpopuler:")

    for kata, jumlah in hasil_urut[:3]:
        print(f"{kata}: {jumlah} kali")


# FITUR 4: CEK KEUNIKAN KATA
def cek_keunikan_kata():
    print("\n=== CEK KEUNIKAN KATA ===")

    if not database_ulasan:
        print("Belum ada ulasan yang tersimpan!")
        return

    gabungan_ulasan = " ".join(database_ulasan)

    daftar_kata = gabungan_ulasan.split()

    kata_unik = set(daftar_kata)

    print("Total seluruh kata:", len(daftar_kata))
    print("Total kata unik:", len(kata_unik))


# FITUR 5: MENU UTAMA
def menu_utama():
    while True:
        print("\n================================")
        print("   PROGRAM ANALISIS ULASAN")
        print("================================")
        print("1. Input dan Validasi Ulasan")
        print("2. Analisis Sentimen")
        print("3. Kata Paling Sering Muncul")
        print("4. Cek Keunikan Kata")
        print("5. Keluar")
        print("================================")

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            input_ulasan()
        elif pilihan == "2":
            analisis_sentimen()
        elif pilihan == "3":
            frekuensi_kata()
        elif pilihan == "4":
            cek_keunikan_kata()
        elif pilihan == "5":
            print("\nTerima kasih telah menggunakan program!")
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid! Silakan pilih 1-5.")


# MENJALANKAN PROGRAM
menu_utama()
