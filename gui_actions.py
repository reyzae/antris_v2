from tkinter import messagebox, simpledialog

from servis_manager import (
    tambah_servis,
    cari_servis,
    ambil_antrean,
    proses_servis_berikutnya
)


def format_rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def ambil_angka(teks):
    """Mengambil angka dari input, contoh: Rp10.000 menjadi 10000."""
    angka = ""
    for karakter in teks:
        if karakter.isdigit():
            angka += karakter
    return angka


def detail_servis(data):
    return (
        f"Nomor Servis   : {data.nomor}\n"
        f"Nama Pelanggan : {data.nama}\n"
        f"Perangkat      : {data.perangkat}\n"
        f"Kerusakan      : {data.kerusakan}\n"
        f"Biaya Servis   : {format_rupiah(data.biaya)}"
    )


def tambah_data_gui(app):
    nama = app.entry_nama.get().strip()
    perangkat = app.entry_perangkat.get().strip()
    kerusakan = app.entry_kerusakan.get().strip()
    biaya_angka = ambil_angka(app.entry_biaya.get())

    if not nama or not perangkat or not kerusakan or not biaya_angka:
        messagebox.showwarning("Peringatan", "Semua data wajib diisi.")
        return

    biaya = int(biaya_angka)
    data_baru = tambah_servis(nama, perangkat, kerusakan, biaya)

    app.refresh_tabel()
    app.kosongkan_input()

    messagebox.showinfo(
        "Berhasil",
        f"Data berhasil ditambahkan.\nNomor servis: {data_baru.nomor}"
    )


def cari_data_gui(app):
    nomor_cari = simpledialog.askstring("Cari Data", "Masukkan nomor servis:")

    if nomor_cari is None:
        return

    hasil = cari_servis(nomor_cari.strip().upper())

    if hasil is None:
        messagebox.showwarning("Tidak Ditemukan", "Nomor servis tidak ditemukan.")
    else:
        messagebox.showinfo("Data Ditemukan", detail_servis(hasil))


def urutkan_data_gui(app):
    antrean = ambil_antrean()

    if not antrean:
        messagebox.showwarning("Antrean Kosong", "Tidak ada data yang dapat diurutkan.")
        return

    pilihan = app.combo_urut.get()

    aturan_sort = {
        "Nama A-Z": (lambda data: data.nama.lower(), False),
        "Nama Z-A": (lambda data: data.nama.lower(), True),
        "Nomor Servis Terlama": (lambda data: data.nomor, False),
        "Nomor Servis Terbaru": (lambda data: data.nomor, True),
        "Biaya Termurah": (lambda data: data.biaya, False),
        "Biaya Termahal": (lambda data: data.biaya, True),
    }

    kunci, dibalik = aturan_sort[pilihan]
    data_urut = sorted(antrean, key=kunci, reverse=dibalik)

    app.refresh_tabel(data_urut)
    messagebox.showinfo("Berhasil", f"Data berhasil diurutkan berdasarkan: {pilihan}")


def proses_antrean_gui(app):
    antrean = ambil_antrean()

    if not antrean:
        messagebox.showwarning("Antrean Kosong", "Tidak ada antrean yang dapat diproses.")
        return

    data = antrean[0]
    konfirmasi = messagebox.askyesno(
        "Proses Antrean",
        f"Proses antrean berikut?\n\n{detail_servis(data)}\n\nLanjutkan proses antrean?"
    )

    if konfirmasi:
        hasil = proses_servis_berikutnya()
        messagebox.showinfo("Antrean Diproses", f"Data berhasil diproses:\n\n{detail_servis(hasil)}")
        app.refresh_tabel()
