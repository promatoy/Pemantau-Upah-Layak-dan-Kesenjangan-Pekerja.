import json
import os


def muat_data(nama_file="./ujian/data.json"):
    """Membaca data dari file JSON. Aman jika file hilang atau rusak."""
    if not os.path.exists(nama_file):
        print(f"[Info] File '{nama_file}' belum ada. Membuat data kosong baru.")
        simpan_data([], nama_file)
        return []

    try:
        with open(nama_file, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
            print("[Peringatan] Format isi JSON bukan list. Mengembalikan list kosong.")
            return []
    except FileNotFoundError:
        print(f"[Error] File '{nama_file}' tidak ditemukan.")
        return []
    except json.JSONDecodeError:
        print(f"[Error] File '{nama_file}' rusak/tidak valid. Menggunakan list kosong.")
        return []


def simpan_data(data, nama_file="./ujian/data.json"):
    """Menyimpan list of dictionary ke file JSON."""
    with open(nama_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)