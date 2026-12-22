from struktur_data.array_dinamis import ArrayDinamis
from struktur_data.hash_table import HashTable
from menu.tabel import cetak_tabel, tabel_bantuan
from fitur.fitur_penerima import jarak_huruf


class FiturBantuan:
    def __init__(self):
        self.daftar = ArrayDinamis()
        self.tabel = HashTable(kapasitas=10, nama_kunci="id_bantuan")

    def muat(self, daftar_bantuan):
        for bantuan in daftar_bantuan:
            self.tambah(bantuan)

    def tambah(self, bantuan):
        if not self.tabel.insert(bantuan):
            return False, f"ID {bantuan.id_bantuan} sudah terdaftar"
        self.daftar.tambah(bantuan)
        return True, f"Bantuan {bantuan.id_bantuan} berhasil ditambahkan"

    def cari(self, id_bantuan):
        return self.tabel.search(id_bantuan)

    def cari_nama(self, nama):
        """Jenis yang memuat teks dicari; jika tidak ada, yang ejaannya paling mendekati."""
        dicari = " ".join(nama.lower().split())
        hasil = ArrayDinamis()
        if not dicari:
            return hasil, False
        for bantuan in self.daftar:
            if dicari in bantuan.jenis.lower():
                hasil.tambah(bantuan)
        if len(hasil) > 0:
            return hasil, False
        terbaik = len(dicari) // 2
        for bantuan in self.daftar:
            lengkap = bantuan.jenis.lower()
            jarak = min(jarak_huruf(dicari, teks) for teks in [lengkap] + lengkap.split())
            if jarak < terbaik:
                terbaik = jarak
                hasil = ArrayDinamis()
            if jarak == terbaik:
                hasil.tambah(bantuan)
        return hasil, True

    def ubah_jumlah(self, id_bantuan, jumlah_baru):
        bantuan = self.cari(id_bantuan)
        if bantuan is None:
            return False, f"Bantuan {id_bantuan} tidak ditemukan"
        if jumlah_baru < 0:
            return False, "Jumlah bantuan tidak boleh negatif"
        bantuan.jumlah = jumlah_baru
        return True, f"Jumlah bantuan {id_bantuan} diubah menjadi {jumlah_baru} {bantuan.satuan}"

    def hapus(self, id_bantuan):
        if not self.tabel.delete(id_bantuan):
            return False, f"Bantuan {id_bantuan} tidak ditemukan"
        indeks = self.daftar.cari("id_bantuan", id_bantuan)
        self.daftar.hapus(indeks)
        return True, f"Bantuan {id_bantuan} berhasil dihapus"

    def tampilkan_semua(self, batas=None):
        jumlah = len(self.daftar) if batas is None else min(batas, len(self.daftar))
        tabel_bantuan([self.daftar.ambil(i) for i in range(jumlah)])
        if len(self.daftar) > jumlah:
            print(f"... dan {len(self.daftar) - jumlah} data lainnya")

    def info_tabel(self):
        cetak_tabel(["Keterangan", "Nilai"], [
            ["Jumlah data (n)", self.tabel.jumlah],
            ["Kapasitas (m)", self.tabel.kapasitas],
            ["Load factor n/m", f"{self.tabel.faktor_beban():.2f}"],
            ["Jumlah tabrakan", self.tabel.jumlah_tabrakan],
            ["Jumlah resize", self.tabel.jumlah_resize],
        ])

    def tampilkan_tabel(self):
        if self.tabel.kapasitas > 40:
            print(f"Kapasitas tabel {self.tabel.kapasitas}, terlalu besar untuk digambar (maks 40)")
            return
        baris = []
        for indeks, rantai in enumerate(self.tabel.ember):
            isi = [data.id_bantuan for data in rantai] if rantai is not None else []
            baris.append([indeks, " -> ".join(isi) if isi else "(kosong)"])
        cetak_tabel(["Ember", "Isi"], baris)

    def __len__(self):
        return len(self.daftar)
