try:
    input1 = int(input("Masukkan angka pertama: "))
    input2 = int(input("Masukkan angka kedua: "))
    jumlah = input1 + input2

except ValueError:
    print("Input harus berupa angka")

else:
    print("Jumlah:", jumlah)