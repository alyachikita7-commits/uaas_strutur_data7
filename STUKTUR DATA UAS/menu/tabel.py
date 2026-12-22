def cetak_tabel(kolom, baris, judul=None):
    data = [[str(nilai) for nilai in b] for b in baris]
    lebar = [len(k) for k in kolom]
    for b in data:
        for i in range(len(kolom)):
            lebar[i] = max(lebar[i], len(b[i]))
    garis = "+" + "+".join("-" * (w + 2) for w in lebar) + "+"

    def rangkai(isi):
        return "|" + "|".join(f" {isi[i]:<{lebar[i]}} " for i in range(len(kolom))) + "|"

    if judul:
        print(f"\n{judul}")
    print(garis)
    print(rangkai(kolom))
    print(garis)
    for b in data:
        print(rangkai(b))
    if not data:
        print(rangkai(["-"] * len(kolom)))
    print(garis)


def tabel_penerima(daftar, judul=None):
    cetak_tabel(["No", "ID", "Nama", "Jumlah Keluarga", "Lokasi"],
                [[n, p.id_penerima, p.nama, p.jumlah_keluarga, p.lokasi]
                 for n, p in enumerate(daftar, start=1)], judul)


def tabel_bantuan(daftar, judul=None):
    cetak_tabel(["No", "ID", "Jenis", "Jumlah", "Satuan"],
                [[n, b.id_bantuan, b.jenis, b.jumlah, b.satuan]
                 for n, b in enumerate(daftar, start=1)], judul)


def tabel_distribusi(daftar, judul=None):
    cetak_tabel(["No", "ID", "ID Penerima", "ID Bantuan", "Tanggal", "Status"],
                [[n, d.id_distribusi, d.id_penerima, d.id_bantuan, d.tanggal, d.status]
                 for n, d in enumerate(daftar, start=1)], judul)


def tabel_relawan(daftar, judul=None):
    cetak_tabel(["No", "ID", "Nama", "ID Posko"],
                [[n, r.id_relawan, r.nama, r.id_posko]
                 for n, r in enumerate(daftar, start=1)], judul)
