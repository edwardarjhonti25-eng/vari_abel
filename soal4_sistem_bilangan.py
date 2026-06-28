"""
=====================================================================
 soal4_sistem_bilangan.py
 Soal 4 : Buat dan tampilkan variabel dengan tipe data desimal, octal,
          hexadesimal, dan biner.
=====================================================================
"""


def jalankan():
    print("\n" + "=" * 55)
    print(" SOAL 4 — SISTEM BILANGAN (DESIMAL, OCTAL, HEXA, BINER)")
    print("=" * 55)

    # ----- Desimal (basis 10) - cara penulisan normal -----
    bil_desimal = 75
    print(f"\nDesimal      : {bil_desimal}  (tipe: {type(bil_desimal)})")

    # ----- Octal (basis 8) - diawali 0o -----
    bil_octal = 0o113          # setara dengan 75 desimal
    print(f"Octal        : {oct(bil_octal)}  -> nilai desimalnya: {bil_octal}  (tipe: {type(bil_octal)})")

    # ----- Hexadesimal (basis 16) - diawali 0x -----
    bil_hexa = 0x4B            # setara dengan 75 desimal
    print(f"Hexadesimal  : {hex(bil_hexa)}  -> nilai desimalnya: {bil_hexa}  (tipe: {type(bil_hexa)})")

    # ----- Biner (basis 2) - diawali 0b -----
    bil_biner = 0b1001011      # setara dengan 75 desimal
    print(f"Biner        : {bin(bil_biner)}  -> nilai desimalnya: {bil_biner}  (tipe: {type(bil_biner)})")

    print("\nCatatan: keempat variabel di atas (octal, hexa, biner) bernilai SAMA")
    print("secara matematis (75 desimal), hanya cara penulisannya yang berbeda.")
    print("Python otomatis menyimpannya sebagai tipe int (integer).")


if __name__ == "__main__":
    jalankan()
