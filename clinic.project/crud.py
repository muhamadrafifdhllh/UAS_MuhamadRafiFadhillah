import csv
import os
from queue import Queue
from hashmap import HashMap

DATA_DIR = "data"
PATIENTS_FILE = f"{DATA_DIR}/patients.csv"
MEDICINES_FILE = f"{DATA_DIR}/medicines.csv"

os.makedirs(DATA_DIR, exist_ok=True)

class ClinicManager:
    def __init__(self):
        self.patient_queue = Queue()
        self.medicine_map = HashMap()
        self.load_data()

    def load_data(self):
        if os.path.exists(PATIENTS_FILE):
            with open(PATIENTS_FILE, mode='r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.patient_queue.enqueue(row)
        else:
            samples = [
                {"id": "1", "nama": "Agung", "umur": "25", "keluhan": "Demam", "status": "Antri"},
                {"id": "2", "nama": "Fikry", "umur": "25", "keluhan": "Batuk", "status": "Antri"}
            ]
            for s in samples:
                self.patient_queue.enqueue(s)
            self._save_patients()

        if os.path.exists(MEDICINES_FILE):
            with open(MEDICINES_FILE, mode='r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    self.medicine_map.set(row['kode'].upper(), row)
        else:
            samples_med = [
                {"kode": "P001", "nama": "Paracetamol", "stok": "100", "harga": "5000"},
                {"kode": "A002", "nama": "Amoxicillin", "stok": "50", "harga": "15000"}
            ]
            for m in samples_med:
                self.medicine_map.set(m['kode'].upper(), m)
            self._save_medicines()

    def _save_patients(self):
        with open(PATIENTS_FILE, mode='w', newline='') as file:
            fieldnames = ['id', 'nama', 'umur', 'keluhan', 'status']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for patient in self.patient_queue.get_all():
                writer.writerow(patient)

    def _save_medicines(self):
        with open(MEDICINES_FILE, mode='w', newline='') as file:
            fieldnames = ['kode', 'nama', 'stok', 'harga']
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for med in self.medicine_map.values():
                writer.writerow(med)

    def _get_next_id(self):
        semua_pasien = self.patient_queue.get_all()
        
        if len(semua_pasien) == 0:
            return "1"
        
        id_terbesar = 0
        for p in semua_pasien:
            try:
                if int(p['id']) > id_terbesar:
                    id_terbesar = int(p['id'])
            except:
                pass
        
        return str(id_terbesar + 1)

    def add_patient(self, nama, umur, keluhan):
        new_id = self._get_next_id()
        patient = {
            'id': new_id,
            'nama': nama.title(),
            'umur': umur,
            'keluhan': keluhan.lower(),
            'status': 'Antri'
        }
        self.patient_queue.enqueue(patient)
        self._save_patients()
        return True

    def get_all_patients_sorted(self):
        patients = self.patient_queue.get_all().copy()
        n = len(patients)
        for i in range(n-1):
            for j in range(n-i-1):
                if patients[j]['nama'].lower() > patients[j+1]['nama'].lower():
                    patients[j], patients[j+1] = patients[j+1], patients[j]
        return patients

    def update_patient_status(self, patient_id, new_status):
        patients = self.patient_queue.get_all()
        for idx, p in enumerate(patients):
            if p['id'] == patient_id:
                p['status'] = new_status.title()
                self.patient_queue.update(idx, p)
                self._save_patients()
                return True
        return False

    def remove_finished_patient(self):
        patients = self.patient_queue.get_all()
        for idx, p in enumerate(patients):
            if p['status'].lower() == 'selesai':
                self.patient_queue.items.pop(idx)
                self._save_patients()
                return p
        return None

    def search_patient_binary(self, target_name):
        sorted_patients = self.get_all_patients_sorted()
        low, high = 0, len(sorted_patients)-1
        while low <= high:
            mid = (low+high)//2
            if sorted_patients[mid]['nama'].lower() == target_name.lower():
                return sorted_patients[mid]
            elif sorted_patients[mid]['nama'].lower() < target_name.lower():
                low = mid+1
            else:
                high = mid-1
        return None

    def search_medicine_by_code(self, code):
        return self.medicine_map.get(code.upper())

    def add_medicine(self, kode, nama, stok, harga):
        med = {'kode': kode.upper(), 'nama': nama.title(), 'stok': stok, 'harga': harga}
        self.medicine_map.set(kode.upper(), med)
        self._save_medicines()
        return True