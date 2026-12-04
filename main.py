#!/usr/bin/env python3
"""Tukang Jam -- Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story to /output/entry.txt.
Deterministic: no input, no network, no randomness; every run writes
the same bytes. The story is 961 characters, inside the bounty cap of
1000 characters; main() asserts the cap before writing, so a future
edit that pushes the story over the cap fails loudly instead of
submitting an over-long entry.
"""

import os

STORY = 'Di toko Pak Wiryo, waktu berdetak dari segala arah. Jam dinding berayun, jam weker berderik, jam tangan berdenyut, seperti paduan suara yang tak tidur.\nSuatu sore, seorang lelaki meletakkan jam tangan di meja. "Jam istriku," katanya. "Ia berhenti di hari ia pergi. Pukul empat lewat dua belas. Bisakah Bapak memperbaikinya?"\nPak Wiryo membuka jam itu. Bukan roda giginya yang rusak—melainkan sehelai rambut, melilit di antara gigi-gigi kecil, menahan waktu. Ia mengangkatnya dengan pinset, bagai mengangkat kenangan.\nJarum detiknya bergetar. Mundur. Sekali. Dua kali. Lalu dari dalam jam itu terdengar suara: "Terima kasih. Sekarang aku bisa pergi dengan tenang."\nLelaki itu menangis dan membayar lebih. Pak Wiryo menolak. "Jam yang sudah selesai tak perlu dibayar," katanya.\nMalam itu, pertama kali dalam dua puluh tahun, Pak Wiryo mengambil kunci jam dinding tokonya—yang mati sejak anaknya merantau—dan memutarnya. Jarumnya bergerak maju, pelan, menuju pagi.'

def main():
    assert len(STORY) <= 1000, "story exceeds the 1000-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(STORY)

if __name__ == "__main__":
    main()
