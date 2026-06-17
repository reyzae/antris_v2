import tkinter as tk
from tkinter import ttk, messagebox

from gui_actions import format_rupiah
from servis_manager import ambil_riwayat


def tampilkan_riwayat_gui(app):
    riwayat = ambil_riwayat()

    if riwayat.kosong():
        messagebox.showinfo("Riwayat Kosong", "Belum ada riwayat servis.")
        return

    window = tk.Toplevel(app.root)
    window.title("Riwayat Servis")
    window.geometry("800x400")

    tk.Label(window, text="RIWAYAT SERVIS", font=("Arial", 14, "bold")).pack(pady=10)

    kolom = ("nomor", "nama", "perangkat", "kerusakan", "biaya")
    tabel = ttk.Treeview(window, columns=kolom, show="headings")

    judul_kolom = {
        "nomor": "Nomor Servis",
        "nama": "Nama",
        "perangkat": "Perangkat",
        "kerusakan": "Kerusakan",
        "biaya": "Biaya"
    }

    lebar_kolom = {
        "nomor": 100,
        "nama": 150,
        "perangkat": 150,
        "kerusakan": 250,
        "biaya": 100
    }

    for nama_kolom in kolom:
        tabel.heading(nama_kolom, text=judul_kolom[nama_kolom])
        tabel.column(nama_kolom, width=lebar_kolom[nama_kolom])

    tabel.pack(fill="both", expand=True, padx=10, pady=10)

    for data in riwayat.ambil_semua_riwayat():
        tabel.insert(
            "",
            "end",
            values=(
                data.nomor,
                data.nama,
                data.perangkat,
                data.kerusakan,
                format_rupiah(data.biaya)
            )
        )
