## Pemantau Upah Layak Dan Kesenjangan Sosial

## 01 Masalah dan Poin SDG
Masih terdapat pekerja dengan upah di bawah standar atau jam kerja melebihi batas wajar, serta kesenjangan gaji yang cukup lebar antarpekerja. Proyek ini membantu memantau kelayakan kerja dan selisih upah secara sederhana.
- **SDG 8:** Pekerjaan Layak dan Pertumbuhan Ekonomi
- **SDG 10:** Berkurangnya Kesenjangan

## 02 Fitur
- Tambah, lihat, ubah, dan hapus data pekerja (CRUD) berbasis *list of dictionary* dengan field `status`.
- Rekap jumlah pekerja berdasarkan `status` menggunakan *loop* dan *dictionary*, serta hitung selisih gaji tertinggi dan terendah.
- Penanganan kesalahan (`ValueError`, angka $\le 0$, indeks salah, `FileNotFoundError`, dan `JSONDecodeError`).

## 03 Cara Menjalankan
1. Pastikan Python 3 terpasang di komputer.
2. Buka terminal di folder `sdg_upah_layak/`.
3. Jalankan perintah:
   ```bash
   python main.py

## 04 Video Dokumentasi
https://drive.google.com/drive/folders/1zkgyuO-jc58yWpit53WEodmgo6LgMlq9?usp=drive_link 