UPAH_MINIMUM = 5000000
JAM_KERJA_MAKSIMAL = 40


def tentukan_status(gaji, jam_kerja):
    """Menentukan status pekerjaan layak berdasarkan standar gaji dan jam kerja."""
    if gaji >= UPAH_MINIMUM and jam_kerja <= JAM_KERJA_MAKSIMAL:
        return "Layak"
    return "Perlu Perhatian"


def tambah_pekerja(data, nama, gaji, jam_kerja):
    """Create: Menambah data pekerja baru ke dalam list."""
    status = tentukan_status(gaji, jam_kerja)
    pekerja_baru = {
        "nama": nama.strip(),
        "gaji": gaji,
        "jam_kerja": jam_kerja,
        "status": status,
    }
    data.append(pekerja_baru)
    return pekerja_baru


def ubah_pekerja(data, indeks, nama_baru, gaji_baru, jam_baru):
    """Update: Mengubah data pekerja berdasarkan indeks (0-based)."""
    if indeks < 0 or indeks >= len(data):
        return False

    status_baru = tentukan_status(gaji_baru, jam_baru)
    data[indeks]["nama"] = nama_baru.strip()
    data[indeks]["gaji"] = gaji_baru
    data[indeks]["jam_kerja"] = jam_baru
    data[indeks]["status"] = status_baru
    return True


def hapus_pekerja(data, indeks):
    """Delete: Menghapus data pekerja berdasarkan indeks (0-based)."""
    if indeks < 0 or indeks >= len(data):
        return None
    return data.pop(indeks)


def hitung_rekap_status(data):
    """Menghitung jumlah pekerja per status menggunakan loop dan dictionary."""
    rekap = {
        "Layak": 0,
        "Perlu Perhatian": 0,
    }
    for item in data:
        status = item.get("status", "Perlu Perhatian")
        if status in rekap:
            rekap[status] += 1
        else:
            rekap[status] = 1
    return rekap


def hitung_kesenjangan(data):
    """Menghitung gaji tertinggi, terendah, dan selisihnya (SDG 10)."""
    if not data:
        return None

    gaji_tertinggi = max(item["gaji"] for item in data)
    gaji_terendah = min(item["gaji"] for item in data)
    selisih = gaji_tertinggi - gaji_terendah
    return {
        "tertinggi": gaji_tertinggi,
        "terendah": gaji_terendah,
        "selisih": selisih,
    }