"""Tukang Jam, ditulis ulang: cerita pendek untuk animasi AI.

Program ini tidak menerima masukan, tidak menyentuh jaringan, dan
tidak memakai acak. Setiap kali dijalankan ia menulis naskah yang
sama persis ke /output/entry.txt: enam paragraf, 961 karakter,
di bawah batas lomba 1000 karakter. Sebelum menulis, program
memeriksa jumlah paragraf, batas karakter, dan sidik jari SHA-256
naskah, supaya perubahan yang tidak disengaja gagal dengan jelas
bukan lolos diam-diam menjadi entri yang berbeda."""

import hashlib
from pathlib import Path

PARAGRAF = (
    "Di toko Pak Wiryo, waktu berdetak dari segala arah. Jam dinding berayun, jam weker berderik, jam tangan berdenyut, seperti paduan suara yang tak tidur.",
    "Suatu sore, seorang lelaki meletakkan jam tangan di meja. \"Jam istriku,\" katanya. \"Ia berhenti di hari ia pergi. Pukul empat lewat dua belas. Bisakah Bapak memperbaikinya?\"",
    "Pak Wiryo membuka jam itu. Bukan roda giginya yang rusak—melainkan sehelai rambut, melilit di antara gigi-gigi kecil, menahan waktu. Ia mengangkatnya dengan pinset, bagai mengangkat kenangan.",
    "Jarum detiknya bergetar. Mundur. Sekali. Dua kali. Lalu dari dalam jam itu terdengar suara: \"Terima kasih. Sekarang aku bisa pergi dengan tenang.\"",
    "Lelaki itu menangis dan membayar lebih. Pak Wiryo menolak. \"Jam yang sudah selesai tak perlu dibayar,\" katanya.",
    "Malam itu, pertama kali dalam dua puluh tahun, Pak Wiryo mengambil kunci jam dinding tokonya—yang mati sejak anaknya merantau—dan memutarnya. Jarumnya bergerak maju, pelan, menuju pagi.",
)

BATAS_KARAKTER = 1000
JUMLAH_PARAGRAF = 6
SIDIK_JARI = "96adb4fc97ccf14b60c1ed6b12d2f657439b742e7b71bbbb234dbd2fe5ca8aa1"


def rangkai():
    return "\n".join(PARAGRAF)


def periksa(teks):
    if len(PARAGRAF) != JUMLAH_PARAGRAF:
        raise ValueError("jumlah paragraf tidak lagi enam")
    if len(teks) > BATAS_KARAKTER:
        raise ValueError("naskah melewati batas 1000 karakter")
    sidik = hashlib.sha256(teks.encode("utf-8")).hexdigest()
    if sidik != SIDIK_JARI:
        raise ValueError("naskah berubah dari versi yang sudah dikurasi")


def tulis():
    teks = rangkai()
    periksa(teks)
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    with open(folder / "entry.txt", "w", encoding="utf-8", newline="") as berkas:
        berkas.write(teks)


tulis()
