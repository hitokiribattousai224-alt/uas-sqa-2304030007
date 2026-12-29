
def validasi_nilai(nilai):
    if not 0 <= nilai <= 100:
        raise ValueError("Nilai harus berada di antara 0 sampai 100")
    return nilai


def nilai_akhir(tugas, uts, uas):
    tugas = validasi_nilai(tugas)
    uts = validasi_nilai(uts)
    uas = validasi_nilai(uas)

    total = tugas * 0.2 + uts * 0.3 + uas * 0.5
    return total


def huruf_mutu(nilai):
    if nilai >= 90:
        return "A"
    elif nilai >= 80:
        return "B"
    elif nilai >= 70:
        return "C"
    elif nilai >= 60:
        return "D"
    else:
        return "E"
