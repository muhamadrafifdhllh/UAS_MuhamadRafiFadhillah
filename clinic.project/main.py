from crud import ClinicManager

def main():
    manager = ClinicManager()
    
    while True:
        print("\n=== SISTEM MANAJEMEN KLINIK ===")
        print("1. Tambah Pasien (Create)")
        print("2. Lihat Semua Pasien (Read + Sorting)")
        print("3. Cari Pasien (Binary Search)")
        print("4. Update Status Pasien")
        print("5. Hapus Pasien Selesai (Dequeue)")
        print("6. Cari Obat via Hash Map")
        print("7. Tambah Obat (Hash Map + CSV)")
        print("8. Keluar")
        
        choice = input("Pilih menu: ")
        
        if choice == '1':
            nama = input("Nama pasien: ")
            umur = input("Umur: ")
            keluhan = input("Keluhan: ")
            manager.add_patient(nama, umur, keluhan)
            print("Pasien berhasil ditambahkan!")
        
        elif choice == '2':
            patients = manager.get_all_patients_sorted()
            print("\nDaftar Pasien (Terurut Nama):")
            for p in patients:
                print(f"{p['id']}. {p['nama']} - {p['umur']}th - {p['keluhan']} - {p['status']}")
        
        elif choice == '3':
            nama = input("Masukkan nama pasien yang dicari: ")
            result = manager.search_patient_binary(nama)
            if result:
                print("Pasien ditemukan:", result)
            else:
                print("Pasien tidak ditemukan.")
        
        elif choice == '4':
            pid = input("ID pasien: ")
            status = input("Status baru (Antri/Diproses/Selesai): ")
            if manager.update_patient_status(pid, status):
                print("Status berhasil diupdate")
            else:
                print("ID tidak ditemukan")
        
        elif choice == '5':
            removed = manager.remove_finished_patient()
            if removed:
                print(f"Pasien {removed['nama']} (Selesai) telah dihapus dari antrian")
            else:
                print("Tidak ada pasien dengan status Selesai")
        
        elif choice == '6':
            kode = input("Masukkan kode obat: ")
            med = manager.search_medicine_by_code(kode)
            if med:
                print(f"Obat: {med['nama']}, Stok: {med['stok']}, Harga: Rp{med['harga']}")
            else:
                print("Obat tidak ditemukan")
        
        elif choice == '7':
            kode = input("Kode obat: ")
            nama = input("Nama obat: ")
            stok = input("Stok: ")
            harga = input("Harga: ")
            manager.add_medicine(kode, nama, stok, harga)
            print("Obat berhasil ditambahkan ke inventori (Hash Map + CSV)")
        
        elif choice == '8':
            print("Terima kasih!")
            break
        
        else:
            print("Pilihan tidak valid")

if __name__ == "__main__":
    main()