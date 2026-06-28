"""
=====================================================================
 soal3_casting.py
 Soal 3 : Lakukan konversi (casting):
          - int  -> str, float, bool
          - str  -> int, float, bool
          - float-> int, str, bool
          - bool -> str, int, float
=====================================================================
"""


def jalankan():
    print("\n" + "=" * 55)
    print(" SOAL 3 — KONVERSI / CASTING TIPE DATA")
    print("=" * 55)

    # ----- Casting dari INT -----
    nilai_int = 25
    print(f"\nNilai awal (int): {nilai_int}")
    print(f"int -> str   : {str(nilai_int)!r:<10} tipe: {type(str(nilai_int))}")
    print(f"int -> float : {float(nilai_int)!r:<10} tipe: {type(float(nilai_int))}")
    print(f"int -> bool  : {bool(nilai_int)!r:<10} tipe: {type(bool(nilai_int))}")
    # Catatan: int -> bool akan False HANYA jika nilainya 0, selain itu True.

    # ----- Casting dari STR -----
    nilai_str = "100"
    print(f"\nNilai awal (str): {nilai_str!r}")
    print(f"str -> int   : {int(nilai_str)!r:<10} tipe: {type(int(nilai_str))}")
    print(f"str -> float : {float(nilai_str)!r:<10} tipe: {type(float(nilai_str))}")
    print(f"str -> bool  : {bool(nilai_str)!r:<10} tipe: {type(bool(nilai_str))}")
    # Catatan: str -> bool akan False HANYA jika string kosong (""),
    # string apa pun yang berisi karakter (termasuk "0") dianggap True.

    # ----- Casting dari FLOAT -----
    nilai_float = 17.9
    print(f"\nNilai awal (float): {nilai_float}")
    print(f"float -> int : {int(nilai_float)!r:<10} tipe: {type(int(nilai_float))}")
    print(f"float -> str : {str(nilai_float)!r:<10} tipe: {type(str(nilai_float))}")
    print(f"float -> bool: {bool(nilai_float)!r:<10} tipe: {type(bool(nilai_float))}")
    # Catatan: float -> int akan membuang bagian desimalnya (dibulatkan ke bawah/truncate).

    # ----- Casting dari BOOL -----
    nilai_bool = True
    print(f"\nNilai awal (bool): {nilai_bool}")
    print(f"bool -> str  : {str(nilai_bool)!r:<10} tipe: {type(str(nilai_bool))}")
    print(f"bool -> int  : {int(nilai_bool)!r:<10} tipe: {type(int(nilai_bool))}")
    print(f"bool -> float: {float(nilai_bool)!r:<10} tipe: {type(float(nilai_bool))}")
    # Catatan: True dianggap 1, False dianggap 0 saat dikonversi ke angka.


if __name__ == "__main__":
    jalankan()
