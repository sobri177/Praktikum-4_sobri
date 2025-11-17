# praktikum 4
# Program untuk menambahkan data siswa ke dalam list
# Data disimpan dalam list of dictionaries untuk kemudahan akses

data_siswa = []  # List kosong untuk menyimpan data siswa

while True:
    # Meminta input data siswa
    nama = input("Masukkan nama siswa: ")
    tugas = float(input("Masukkan nilai tugas: "))
    uts = float(input("Masukkan nilai UTS: "))
    uas = float(input("Masukkan nilai UAS: "))
    
    # Hitung nilai akhir
    nilai_akhir = (tugas * 0.3) + (uts * 0.35) + (uas * 0.35)
    
    # Simpan data ke dalam dictionary dan tambahkan ke list
    siswa = {
        "nama": nama,
        "tugas": tugas,
        "uts": uts,
        "uas": uas,
        "nilai_akhir": round(nilai_akhir, 2)  # Dibulatkan 2 desimal
    }
    data_siswa.append(siswa)
    
    # Tanya apakah ingin tambah data lagi
    lagi = input("Tambah data lagi? (y/t): ").lower()
    if lagi == 't':
        break

# Tampilkan daftar data siswa
print("\nDaftar Data Siswa:")
print("-" * 50)
for i, siswa in enumerate(data_siswa, start=1):
    print(f"{i}. Nama: {siswa['nama']}")
    print(f"   Tugas: {siswa['tugas']}, UTS: {siswa['uts']}, UAS: {siswa['uas']}")
    print(f"   Nilai Akhir: {siswa['nilai_akhir']}")
    print("-" * 30)
