import heapq

class EmergencyQueue:
    def __init__(self):
        self.queue = [] # Inisialisiasi daftar kosong sebahai heap
        
    def add_patient(self, name, priority):
        heapq.heappush(self.queue, (priority, name)) 

    def process_patient(self):
        if not self.is_empty():
            return heapq.heappop(self.queue)[1] # Mengembalikan nama pasien 
        else:
            return "Antrian kosong"
        
    def display_queue(self):
        sorted_queue = sorted(self.queue) # sort berdasarkan prioritas
        print([patient[1]for patient in sorted_queue]) # Menampilkan nama pasien dalam urutan prioritas

    def is_empty(self):
        return len(self.queue) == 0
    
if __name__ == "__main__":
    queue = EmergencyQueue()
    
    #Tambah pasien
    queue.add_patient("Andi", 2) # Serius
    queue.add_patient("Budi", 1)   # Kritis
    queue.add_patient("Citra", 3) # Ringan
    queue.add_patient("Dewi", 1) # Kritis

    # Menampilkan antrian s
    print("Antrian saat ini:")
    queue.display_queue()

    # Proses pasien
    print("Pasien diproses:", queue.process_patient())   
    
     # Tampilkan antrian setelah pemrosesan
    queue.display_queue()