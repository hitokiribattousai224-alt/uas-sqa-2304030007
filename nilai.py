def nilai_akhir(tugas, uts, uas):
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
