data_buku = []
kapasitas = 10
nomor_baru = 1
password_admin = "12345"
username_admin = "admin"
denda_per_hari = 50000

# -----------------Fungsi untuk memasukkan angka-----------------
def input_angka(pesan):
    try:
        return int(input(pesan))
    except ValueError:
        print("Masukkan angka yang benar!")
        return None

# -----------------Fungsi mencari buku berdasarkan nomor-----------------
def cari_buku(nomor):
    for buku in data_buku:
        if buku["nomor"] == nomor:
            return buku
    return None

# -----------------LOGIN ADMIN-----------------
def login_admin():
    for percobaan in range(3):
        username = input("Masukkan Username Admin: ")
        password = input("Masukkan Password Admin: ")

        if username == username_admin and password == password_admin:
            print("\nLogin berhasil!")
            dashboard_admin()
            return
        else:
            print("Username atau password salah!")

    print("Kesempatan login habis.")

# -----------------TAMBAH BUKU-----------------
def tambah_buku():
    global nomor_baru

    if len(data_buku) >= kapasitas:
        print("Kapasitas buku sudah penuh!")
        return

    judul = input("Masukkan judul buku: ")
    penulis = input("Masukkan nama penulis: ")

    if judul == "" or penulis == "":
        print("Judul dan penulis tidak boleh kosong!")
        return

    buku = {
        "nomor": nomor_baru,
        "judul": judul,
        "penulis": penulis,
        "status": "Tersedia"
    }

    data_buku.append(buku)
    print("Buku berhasil ditambahkan!")
    nomor_baru += 1

# -----------------TAMPILKAN BUKU-----------------
def tampilkan_buku():
    if len(data_buku) == 0:
        print("Belum ada data buku.")
        return

    print("\n===== DAFTAR BUKU =====")
    for buku in data_buku:
        print("----------------------")
        print("Nomor   :", buku["nomor"])
        print("Judul   :", buku["judul"])
        print("Penulis :", buku["penulis"])
        print("Status  :", buku["status"])

# -----------------UBAH DATA BUKU-----------------
def ubah_buku():
    tampilkan_buku()

    nomor = input_angka("\nMasukkan nomor buku: ")
    if nomor is None:
        return

    buku = cari_buku(nomor)

    if buku is None:
        print("Buku tidak ditemukan!")
        return

    buku["judul"] = input("Judul baru: ")
    buku["penulis"] = input("Penulis baru: ")

    print("Data buku berhasil diubah!")

# -----------------HAPUS BUKU-----------------
def hapus_buku():
    tampilkan_buku()

    nomor = input_angka("\nMasukkan nomor buku: ")
    if nomor is None:
        return

    buku = cari_buku(nomor)

    if buku is None:
        print("Buku tidak ditemukan!")
    elif buku["status"] == "Dipinjam":
        print("Buku sedang dipinjam dan tidak bisa dihapus!")
    else:
        data_buku.remove(buku)
        print("Buku berhasil dihapus!")

# -----------------DAFTAR BUKU YANG DIPINJAM-----------------
def daftar_peminjaman():
    ditemukan = False

    print("\n===== DAFTAR PEMINJAMAN =====")
    for buku in data_buku:
        if buku["status"] == "Dipinjam":
            ditemukan = True
            print("Nomor        :", buku["nomor"])
            print("Judul        :", buku["judul"])
            print("Lama pinjam  :", buku["lama_pinjam"], "hari")
            print("----------------------")

    if not ditemukan:
        print("Belum ada buku yang dipinjam.")

# -----------------CARI BUKU-----------------
def cari_buku_judul():
    kata = input("Masukkan judul buku: ").lower()

    if kata == "":
        print("Judul tidak boleh kosong!")
        return

    ditemukan = False

    for buku in data_buku:
        if kata in buku["judul"].lower():
            print("\nNomor   :", buku["nomor"])
            print("Judul   :", buku["judul"])
            print("Penulis :", buku["penulis"])
            print("Status  :", buku["status"])
            ditemukan = True

    if not ditemukan:
        print("Buku tidak ditemukan!")

# -----------------PEMINJAMAN BUKU-----------------
def pinjam_buku():
    tampilkan_buku()

    nomor = input_angka("\nMasukkan nomor buku: ")
    if nomor is None:
        return

    buku = cari_buku(nomor)

    if buku is None:
        print("Buku tidak ditemukan!")
        return

    if buku["status"] == "Dipinjam":
        print("Buku sedang dipinjam!")
        return

    lama = input_angka("Berapa hari ingin meminjam? ")

    if lama is None or lama <= 0:
        print("Lama peminjaman harus lebih dari 0 hari!")
        return

    buku["status"] = "Dipinjam"
    buku["lama_pinjam"] = lama

    print("\nPeminjaman berhasil!")
    print("Lama peminjaman:", lama, "hari")
    print("Harap mengembalikan buku tepat waktu.")
    print("Denda keterlambatan Rp50.000 per hari.")

# -----------------PENGEMBALIAN BUKU-----------------
def kembalikan_buku():
    tampilkan_buku()

    nomor = input_angka("\nMasukkan nomor buku: ")
    if nomor is None:
        return

    buku = cari_buku(nomor)

    if buku is None:
        print("Buku tidak ditemukan!")
        return

    if buku["status"] == "Tersedia":
        print("Buku belum dipinjam!")
        return

    terlambat = input_angka("Berapa hari terlambat? (0 jika tepat waktu): ")

    if terlambat is None or terlambat < 0:
        print("Jumlah hari tidak valid!")
        return

    denda = terlambat * denda_per_hari

    buku["status"] = "Tersedia"
    del buku["lama_pinjam"]

    print("\nBuku berhasil dikembalikan!")
    print("Total denda: Rp", denda)

# -----------------DASHBOARD ADMIN-----------------
def dashboard_admin():
    while True:
        print("\n===== DASHBOARD ADMIN =====")
        print("1. Tambah Buku")
        print("2. Tampilkan Buku")
        print("3. Ubah Data Buku")
        print("4. Hapus Buku")
        print("5. Daftar Peminjaman")
        print("6. Logout")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tambah_buku()
        elif pilih == "2":
            tampilkan_buku()
        elif pilih == "3":
            ubah_buku()
        elif pilih == "4":
            hapus_buku()
        elif pilih == "5":
            daftar_peminjaman()
        elif pilih == "6":
            print("Berhasil logout.")
            break
        else:
            print("Pilihan tidak tersedia!")

# -----------------MENU PENGUNJUNG-----------------
def menu_pengunjung():
    while True:
        print("\n===== MENU PENGUNJUNG =====")
        print("1. Lihat Daftar Buku")
        print("2. Cari Buku")
        print("3. Pinjam Buku")
        print("4. Kembalikan Buku")
        print("5. Kembali")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tampilkan_buku()
        elif pilih == "2":
            cari_buku_judul()
        elif pilih == "3":
            pinjam_buku()
        elif pilih == "4":
            kembalikan_buku()
        elif pilih == "5":
            break
        else:
            print("Pilihan tidak tersedia!")

# -----------------PROGRAM UTAMA-----------------
while True:
    print("\n===== PERPUSTAKAAN MINI =====")
    print("1. Admin")
    print("2. Pengunjung")
    print("3. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        login_admin()
    elif pilihan == "2":
        menu_pengunjung()
    elif pilihan == "3":
        print("Terima kasih telah menggunakan Perpustakaan Mini!")
        break
    else:
        print("Pilihan tidak tersedia!")
