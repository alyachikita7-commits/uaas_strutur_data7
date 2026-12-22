class Penguji:
    def __init__(self, nama):
        self.nama = nama
        self.lulus = 0
        self.gagal = 0
        self.terbuka = False

    def _tutup(self):
        if self.terbuka:
            print("+--------+" + "-" * 66 + "+")
            self.terbuka = False

    def kelompok(self, judul):
        self._tutup()
        garis = "+--------+" + "-" * 66 + "+"
        print(f"\n{judul}\n{garis}\n| {'Hasil':<6} | {'Pengujian':<64} |\n{garis}")
        self.terbuka = True

    def cek(self, kondisi, deskripsi):
        if kondisi:
            self.lulus += 1
            print(f"| LULUS  | {deskripsi:<64} |")
        else:
            self.gagal += 1
            print(f"| GAGAL  | {deskripsi:<64} |")

    def cek_error(self, fungsi, jenis_error, deskripsi):
        try:
            fungsi()
        except jenis_error:
            self.cek(True, deskripsi)
        else:
            self.cek(False, deskripsi)

    def ringkasan(self):
        self._tutup()
        total = self.lulus + self.gagal
        print(f"\n{self.nama}: {self.lulus}/{total} pengujian lulus")
        return self.gagal == 0


def ke_teks(daftar, nama_atribut=None):
    hasil = []
    for item in daftar:
        hasil.append(getattr(item, nama_atribut) if nama_atribut else item)
    return hasil
