import datetime

catatan = []
target_harian = 0

def tambah_catatan():
    mapel = input("Masukkan mapel: ")
    topik = input("Masukkan topik: ")
    durasi = int(input("Masukkan durasi belajar (menit): "))
    catatan.append({'mapel': mapel, 'topik': topik, 'durasi': durasi, 'tanggal': datetime.date.today()})
    print("Catatan berhasil ditambahkan!")

def lihat_catatan():
    if not catatan:
        print("Belum ada catatan belajar.")
        return
    print("\n=== Daftar Catatan Belajar ===")
    for i, item in enumerate(catatan, start=1):
        print(f"{i}. Mapel: {item['mapel']}, Topik: {item['topik']}, Durasi: {item['durasi']} menit")
    print()

def total_waktu():
    if not catatan:
        print("Belum ada catatan belajar.")
        return
    total = sum(item['durasi'] for item in catatan)
    print(f"Total waktu belajar: {total} menit")

def set_target_harian():
    global target_harian
    target_harian = int(input("Masukkan target harian (menit): "))
    print(f"Target harian diset ke {target_harian} menit")

def ringkasan_mingguan():
    today = datetime.date.today()
    start_week = today - datetime.timedelta(days=today.weekday())  # Monday
    total_minggu = sum(item['durasi'] for item in catatan if start_week <= item['tanggal'] <= today)
    rata_rata = total_minggu / 7 if total_minggu > 0 else 0
    print(f"Ringkasan mingguan: Total {total_minggu} menit, Rata-rata harian {rata_rata:.2f} menit")
    if target_harian > 0:
        tercapai = sum(item['durasi'] for item in catatan if item['tanggal'] == today) >= target_harian
        print(f"Target harian hari ini: {'Tercapai' if tercapai else 'Belum tercapai'}")

def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Set target harian")
    print("5. Ringkasan mingguan")
    print("6. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        set_target_harian()
    elif pilihan == "5":
        ringkasan_mingguan()
    elif pilihan == "6":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("Pilihan tidak valid")