from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.bst import BST
from menu.tabel import tabel_penerima


def jarak_huruf(a, b):
    sebelum = list(range(len(b) + 1))
    for i, huruf_a in enumerate(a, start=1):
        sekarang = [i]
        for j, huruf_b in enumerate(b, start=1):
            sekarang.append(min(sebelum[j] + 1, sekarang[j - 1] + 1,
                                sebelum[j - 1] + (huruf_a != huruf_b)))
        sebelum = sekarang
    return sebelum[-1]


class FiturPenerima:
    def __init__(self):
        self.daftar = ArrayDinamis()
        self.pohon = BST("id_penerima")

    def muat(self, daftar_penerima):
        for penerima in daftar_penerima:
            self.tambah(penerima)

    def tambah(self, penerima):
        if not self.pohon.insert(penerima):
            return False, f"ID {penerima.id_penerima} sudah terdaftar"
        self.daftar.tambah(penerima)
        return True, f"Penerima {penerima.id_penerima} berhasil ditambahkan"

    def cari(self, id_penerima):
        return self.pohon.search(id_penerima)

    def ubah(self, id_penerima, nama, jumlah_keluarga, lokasi):
        penerima = self.cari(id_penerima)
        if penerima is None:
            return False, f"Penerima {id_penerima} tidak ditemukan"
        if jumlah_keluarga < 1:
            return False, "Jumlah anggota keluarga minimal 1"
        penerima.nama = nama
        penerima.jumlah_keluarga = jumlah_keluarga
        penerima.lokasi = lokasi
        return True, f"Penerima {id_penerima} berhasil diubah"

    def hapus(self, id_penerima):
        if not self.pohon.delete(id_penerima):
            return False, f"Penerima {id_penerima} tidak ditemukan"
        indeks = self.daftar.cari("id_penerima", id_penerima)
        self.daftar.hapus(indeks)
        return True, f"Penerima {id_penerima} berhasil dihapus"

    def tampilkan_semua(self, batas=None):
        self._cetak(self.daftar, batas)

    def tampilkan_urut(self, batas=None):
        self._cetak(self.pohon.inorder(), batas)

    def _cetak(self, daftar, batas):
        terpilih = []
        for penerima in daftar:
            if batas is not None and len(terpilih) == batas:
                break
            terpilih.append(penerima)
        tabel_penerima(terpilih)
        if len(daftar) > len(terpilih):
            print(f"... dan {len(daftar) - len(terpilih)} data lainnya")

    def cari_nama(self, nama):
        """Nama yang memuat teks dicari; jika tidak ada, yang ejaannya paling mendekati."""
        dicari = " ".join(nama.lower().split())
        hasil = ArrayDinamis()
        if not dicari:
            return hasil, False
        for penerima in self.daftar:
            if dicari in penerima.nama.lower():
                hasil.tambah(penerima)
        if len(hasil) > 0:
            return hasil, False
        terbaik = len(dicari) // 2
        for penerima in self.daftar:
            lengkap = penerima.nama.lower()
            jarak = min(jarak_huruf(dicari, teks) for teks in [lengkap] + lengkap.split())
            if jarak < terbaik:
                terbaik = jarak
                hasil = ArrayDinamis()
            if jarak == terbaik:
                hasil.tambah(penerima)
        return hasil, True

    def tampilkan_pohon(self):
        if len(self.pohon) > 31:
            print(f"Pohon berisi {len(self.pohon)} simpul, terlalu besar untuk digambar (maks 31)")
            return
        self.pohon.tampilkan_pohon()

    def __len__(self):
        return len(self.daftar)
