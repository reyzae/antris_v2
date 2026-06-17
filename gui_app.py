import tkinter as tk
from tkinter import ttk

from gui_actions import (
    tambah_data_gui,
    cari_data_gui,
    urutkan_data_gui,
    proses_antrean_gui,
    ambil_angka,
    format_rupiah
)
from gui_riwayat import tampilkan_riwayat_gui
from servis_manager import ambil_antrean


class AplikasiAntris:
    def __init__(self, root):
        self.root = root
        self.root.title("ANTRIS - Aplikasi Antrean Servis")
        self.root.geometry("1150x650")
        self.root.minsize(1050, 620)
        self.buat_tampilan()

    def buat_tampilan(self):
        tk.Label(
            self.root,
            text="ANTRIS - Aplikasi Antrean Servis",
            font=("Arial", 18, "bold")
        ).pack(pady=(15, 10))

        frame_utama = tk.Frame(self.root)
        frame_utama.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        frame_kiri = tk.Frame(frame_utama, width=280)
        frame_kiri.pack(side="left", fill="y", padx=(0, 20))
        frame_kiri.pack_propagate(False)

        frame_kanan = tk.Frame(frame_utama)
        frame_kanan.pack(side="left", fill="both", expand=True)

        self.buat_form(frame_kiri)
        self.buat_menu(frame_kiri)
        self.buat_tabel(frame_kanan)

        self.refresh_tabel()

    def buat_judul_bagian(self, parent, teks):
        tk.Label(parent, text=teks, font=("Arial", 12, "bold")).pack(
            anchor="w",
            pady=(0, 8)
        )

    def buat_input(self, parent, teks_label):
        tk.Label(parent, text=teks_label).pack(anchor="w")
        entry = tk.Entry(parent, width=34)
        entry.pack(anchor="w", pady=(0, 7))
        return entry

    def buat_tombol(self, parent, teks, perintah):
        tk.Button(parent, text=teks, width=28, command=perintah).pack(
            anchor="w",
            pady=2
        )

    def buat_form(self, parent):
        self.buat_judul_bagian(parent, "Form Data Servis")

        self.entry_nama = self.buat_input(parent, "Nama Pelanggan")
        self.entry_perangkat = self.buat_input(parent, "Jenis Perangkat")
        self.entry_kerusakan = self.buat_input(parent, "Jenis Kerusakan")
        self.entry_biaya = self.buat_input(parent, "Biaya Servis")
        self.entry_biaya.bind("<KeyRelease>", self.format_biaya_input)

        self.buat_tombol(parent, "Bersihkan Form", self.kosongkan_input)

    def buat_menu(self, parent):
        self.buat_judul_bagian(parent, "Menu Aksi")

        daftar_tombol = [
            ("Tambah Data", lambda: tambah_data_gui(self)),
            ("Cari Data", lambda: cari_data_gui(self)),
            ("Proses Antrean", lambda: proses_antrean_gui(self)),
            ("Tampilkan Riwayat", lambda: tampilkan_riwayat_gui(self)),
        ]

        for teks, perintah in daftar_tombol:
            self.buat_tombol(parent, teks, perintah)

        tk.Label(parent, text="Urutkan Tampilan Berdasarkan").pack(
            anchor="w",
            pady=(8, 2)
        )

        self.combo_urut = ttk.Combobox(
            parent,
            values=[
                "Nama A-Z",
                "Nama Z-A",
                "Nomor Servis Terlama",
                "Nomor Servis Terbaru",
                "Biaya Termurah",
                "Biaya Termahal"
            ],
            state="readonly",
            width=25
        )
        self.combo_urut.current(0)
        self.combo_urut.pack(anchor="w", pady=(0, 6))
        self.combo_urut.bind("<<ComboboxSelected>>", lambda event: urutkan_data_gui(self))

    def buat_tabel(self, parent):
        self.buat_judul_bagian(parent, "Daftar Antrean Servis")

        frame_tabel = tk.Frame(parent)
        frame_tabel.pack(fill="both", expand=True)

        kolom = ("nomor", "nama", "perangkat", "kerusakan", "biaya")
        self.tabel = ttk.Treeview(frame_tabel, columns=kolom, show="headings")

        judul_kolom = {
            "nomor": "Nomor Servis",
            "nama": "Nama",
            "perangkat": "Perangkat",
            "kerusakan": "Kerusakan",
            "biaya": "Biaya"
        }

        lebar_kolom = {
            "nomor": 120,
            "nama": 160,
            "perangkat": 150,
            "kerusakan": 260,
            "biaya": 140
        }

        for nama_kolom in kolom:
            self.tabel.heading(nama_kolom, text=judul_kolom[nama_kolom])
            self.tabel.column(nama_kolom, width=lebar_kolom[nama_kolom])

        scrollbar_y = ttk.Scrollbar(frame_tabel, orient="vertical", command=self.tabel.yview)
        self.tabel.configure(yscrollcommand=scrollbar_y.set)

        self.tabel.pack(side="left", fill="both", expand=True)
        scrollbar_y.pack(side="right", fill="y")

    def refresh_tabel(self, data=None):
        for item in self.tabel.get_children():
            self.tabel.delete(item)

        if data is None:
            data = ambil_antrean()

        for servis in data:
            self.tabel.insert(
                "",
                "end",
                values=(
                    servis.nomor,
                    servis.nama,
                    servis.perangkat,
                    servis.kerusakan,
                    format_rupiah(servis.biaya)
                )
            )

    def kosongkan_input(self):
        for entry in [self.entry_nama, self.entry_perangkat, self.entry_kerusakan, self.entry_biaya]:
            entry.delete(0, tk.END)
        self.entry_nama.focus()

    def format_biaya_input(self, event=None):
        angka = ambil_angka(self.entry_biaya.get())

        self.entry_biaya.delete(0, tk.END)

        if angka:
            self.entry_biaya.insert(0, format_rupiah(int(angka)))


def jalankan_aplikasi():
    root = tk.Tk()
    AplikasiAntris(root)
    root.mainloop()
