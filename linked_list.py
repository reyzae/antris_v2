class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class RiwayatServis:
    def __init__(self):
        self.head = None

    def tambah_riwayat(self, data):
        node_baru = Node(data)

        if self.head is None:
            self.head = node_baru
        else:
            bantu = self.head

            while bantu.next is not None:
                bantu = bantu.next

            bantu.next = node_baru

    def ambil_semua_riwayat(self):
        hasil = []
        bantu = self.head

        while bantu is not None:
            hasil.append(bantu.data)
            bantu = bantu.next

        return hasil

    def kosong(self):
        return self.head is None
    
