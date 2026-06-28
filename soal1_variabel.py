"""
=====================================================================
 soal1_variabel.py
 Soal 1 : Buat variable name, age, address, province, scorePython
          dan isikan nilainya sesuai jenis masing-masing.
 Soal 2 : Tampilkan masing-masing nilai tersebut dan tipe datanya.
=====================================================================
"""

# ----- SOAL 1: Deklarasi variabel sesuai jenis datanya -----
name = "Putri Ramadhani"      # str    -> nama adalah teks
age = 20                      # int    -> umur adalah angka bulat
address = "Jl. Raya Sukabumi No. 12"  # str -> alamat adalah teks
province = "Jawa Barat"       # str    -> nama provinsi adalah teks
scorePython = 88.5            # float  -> nilai bisa berupa angka desimal


def jalankan():
    # ----- SOAL 2: Tampilkan nilai dan tipe data masing-masing variabel -----
    print("=" * 55)
    print(" SOAL 1 & 2 — VARIABEL DAN TIPE DATA")
    print("=" * 55)

    print(f"name        = {name!r:<25} | tipe: {type(name)}")
    print(f"age         = {age!r:<25} | tipe: {type(age)}")
    print(f"address     = {address!r:<25} | tipe: {type(address)}")
    print(f"province    = {province!r:<25} | tipe: {type(province)}")
    print(f"scorePython = {scorePython!r:<25} | tipe: {type(scorePython)}")


if __name__ == "__main__":
    jalankan()
