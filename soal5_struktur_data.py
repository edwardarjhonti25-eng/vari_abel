"""
=====================================================================
 soal5_struktur_data.py
 Soal 5 : Buat dan tampilkan variabel list, tuple, dictionary,
          dan list of dictionary.
=====================================================================
"""


def jalankan():
    print("\n" + "=" * 55)
    print(" SOAL 5 — LIST, TUPLE, DICTIONARY, LIST OF DICTIONARY")
    print("=" * 55)

    # ----- LIST -----
    # List: kumpulan data yang urutannya bisa diubah (mutable),
    # ditandai dengan tanda kurung siku [ ].
    daftar_matkul = ["Dasar Pemrograman", "Basis Data", "Kalkulus", "Jaringan Komputer"]
    print(f"\nList (daftar_matkul):\n{daftar_matkul}")
    print(f"Tipe data: {type(daftar_matkul)}")

    # ----- TUPLE -----
    # Tuple: kumpulan data yang urutannya TIDAK bisa diubah (immutable),
    # ditandai dengan tanda kurung ( ).
    koordinat_kampus = (-6.9296, 106.9253)   # (latitude, longitude)
    print(f"\nTuple (koordinat_kampus):\n{koordinat_kampus}")
    print(f"Tipe data: {type(koordinat_kampus)}")

    # ----- DICTIONARY -----
    # Dictionary: kumpulan data berbentuk pasangan key-value,
    # ditandai dengan tanda kurung kurawal { }.
    data_mahasiswa = {
        "name": "Putri Ramadhani",
        "age": 20,
        "province": "Jawa Barat",
        "scorePython": 88.5
    }
    print(f"\nDictionary (data_mahasiswa):\n{data_mahasiswa}")
    print(f"Tipe data: {type(data_mahasiswa)}")

    # ----- LIST OF DICTIONARY -----
    # Gabungan list dan dictionary: berguna untuk menyimpan
    # banyak data mahasiswa sekaligus dalam satu variabel.
    daftar_mahasiswa = [
        {"name": "Putri Ramadhani", "age": 20, "scorePython": 88.5},
        {"name": "Andi Saputra",    "age": 19, "scorePython": 75.0},
        {"name": "Budi Setiawan",   "age": 21, "scorePython": 92.3},
    ]
    print(f"\nList of Dictionary (daftar_mahasiswa):")
    for i, mhs in enumerate(daftar_mahasiswa, start=1):
        print(f"  {i}. {mhs}")
    print(f"Tipe data: {type(daftar_mahasiswa)}")
    print(f"Tipe data setiap elemennya: {type(daftar_mahasiswa[0])}")


if __name__ == "__main__":
    jalankan()
