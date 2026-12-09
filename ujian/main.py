from db_manager import muat_data, simpan_data
from logika import (
    hitung_kesenjangan,
    hitung_rekap_status,
    hapus_pekerja,
    tambah_pekerja,
    ubah_pekerja,
)


def minta_angka_positif(pesan):
    """Meminta input angka bulat > 0 dan tahan terhadap ValueError."""
    while True:
        try:
            nilai = int(input(pesan))
            if nilai <= 0:
                print("[Error] Angka harus lebih dari 0. Coba lagi.")
                continue
            return nilai
        except ValueError:
            print("[Error] Input harus berupa angka (bukan huruf). Coba lagi.")


def tampilkan_data(data):
    """Read: Menampilkan seluruh data pekerja."""
    print("\n=== DAFTAR DATA PEKERJA ===")
    if not data:
        print("Belum ada data pekerja.")
        return

    for i, p in enumerate(data, start=1):
        print(
            f"{i}. {p['nama']} | Gaji: Rp{p['gaji']:,} | "
            f"Jam Kerja: {p['jam_kerja']} jam/minggu | Status: {p['status']}"
        )


def tampilkan_rekap(data):
    """Menampilkan rekap jumlah per status dan selisih kesenjangan upah."""
    print("\n=== REKAP STATUS & KESENJANGAN ===")
    rekap = hitung_rekap_status(data)
    for status, jumlah in rekap.items():
        print(f"- {status}: {jumlah} orang")

    kesenjangan = hitung_kesenjangan(data)
    if kesenjangan:
        print(f"- Gaji Tertinggi : Rp{kesenjangan['tertinggi']:,}")
        print(f"- Gaji Terendah  : Rp{kesenjangan['terendah']:,}")
        print(f"- Selisih Upah   : Rp{kesenjangan['selisih']:,}")
    else:
        print("- Selisih Upah   : Belum ada data")


def jalankan():
    data = muat_data("./ujian/data.json")

    while True:
        print("\n=== PEMANTAU UPAH LAYAK & KESENJANGAN (SDG 8 & 10) ===")
        print("1. Tambah Data Pekerja (Create)")
        print("2. Lihat Data Pekerja (Read)")
        print("3. Ubah Data Pekerja (Update)")
        print("4. Hapus Data Pekerja (Delete)")
        print("5. Rekap Status & Kesenjangan")
        print("6. Keluar")

        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == "1":
            nama = input("Nama pekerja: ").strip()
            if not nama:
                print("[Error] Nama tidak boleh kosong.")
                continue
            gaji = minta_angka_positif("Gaji per bulan (Rp): ")
            jam = minta_angka_positif("Jam kerja per minggu: ")
            baru = tambah_pekerja(data, nama, gaji, jam)
            simpan_data(data, "./ujian/data.json")
            print(f"[Sukses] Data '{baru['nama']}' ditambahkan (Status: {baru['status']}).")

        elif pilihan == "2":
            tampilkan_data(data)

        elif pilihan == "3":
            tampilkan_data(data)
            if not data:
                continue
            no = minta_angka_positif("Nomor data yang ingin diubah: ")
            nama_baru = input("Nama baru: ").strip()
            if not nama_baru:
                print("[Error] Nama baru tidak boleh kosong.")
                continue
            gaji_baru = minta_angka_positif("Gaji baru (Rp): ")
            jam_baru = minta_angka_positif("Jam kerja baru per minggu: ")

            if ubah_pekerja(data, no - 1, nama_baru, gaji_baru, jam_baru):
                simpan_data(data, "data.json")
                print("[Sukses] Data berhasil diperbarui.")
            else:
                print("[Error] Nomor/indeks data tidak ditemukan.")

        elif pilihan == "4":
            tampilkan_data(data)
            if not data:
                continue
            no = minta_angka_positif("Nomor data yang ingin dihapus: ")
            terhapus = hapus_pekerja(data, no - 1)
            if terhapus:
                simpan_data(data, "./ujian/data.json")
                print(f"[Sukses] Data '{terhapus['nama']}' berhasil dihapus.")
            else:
                print("[Error] Nomor/indeks data tidak ditemukan.")

        elif pilihan == "5":
            tampilkan_rekap(data)

        elif pilihan == "6":
            simpan_data(data, "./ujian/data.json")
            print("Terima kasih. Program selesai.")
            break

        else:
            print("[Error] Pilihan menu tidak valid. Masukkan angka 1-6.")


if __name__ == "__main__":
    jalankan()