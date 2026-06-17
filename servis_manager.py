from models import Servis
from searching import linear_search
from sorting import bubble_sort_nama
import data_servis


def buat_nomor_servis():
    nomor = f"SRV{data_servis.nomor_berikutnya:03d}"
    data_servis.nomor_berikutnya += 1
    return nomor


def tambah_servis(nama, perangkat, kerusakan, biaya):
    nomor = buat_nomor_servis()

    data_baru = Servis(
        nomor,
        nama,
        perangkat,
        kerusakan,
        biaya
    )

    # Queue: data baru masuk ke belakang antrean
    data_servis.antrean_servis.append(data_baru)

    return data_baru


def ambil_antrean():
    return data_servis.antrean_servis


def cari_servis(nomor_cari):
    return linear_search(data_servis.antrean_servis, nomor_cari)


def urutkan_servis_berdasarkan_nama():
    bubble_sort_nama(data_servis.antrean_servis)
    return data_servis.antrean_servis


def proses_servis_berikutnya():
    if len(data_servis.antrean_servis) == 0:
        return None

    # Queue FIFO: data paling depan diproses duluan
    data_diproses = data_servis.antrean_servis.pop(0)

    # Masuk ke linked list riwayat
    data_servis.riwayat_servis.tambah_riwayat(data_diproses)

    return data_diproses


def ambil_riwayat():
    return data_servis.riwayat_servis