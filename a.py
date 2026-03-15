from pathlib import Path

path = Path("guest_book.txt")

while True:
    nama = input("Masukkan angka Anda : ")
    
   
    with path.open("a") as file:
        file.write(nama + "\n")

    print("Semua nama berhasil disimpan")