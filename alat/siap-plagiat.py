#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DCI SEO Auditor - siapkan payload JustDone Plagiarism untuk operator (manusia).

Aturan AGENT.md Section 6: pemeriksaan plagiarisme dikerjakan operator, bukan agent.
Skrip ini hanya menyiapkan bahan pindai dengan pembersih yang sama dengan siap-zerogpt.py
(teks murni tanpa HTML, shortcode, dan blok editor; dipecah maksimal 15.000 karakter per
bagian), lalu simpan sebagai payload-plagiat.txt di folder artikel yang sama.

Pakai (dari ROOT project):
  python -I -X utf8 alat/siap-plagiat.py "klien/<Klien>/artikel/<YYYY Bulan>/<Slug> - Humanized.txt"

Keluaran: payload-plagiat.txt (satu bagian bila muat). Exit 0 sukses,
2 masukan tidak bisa diproses.

Author: Duta Corpora Indonesia (DCI)
Copyright (c) 2026 Duta Corpora Indonesia - All rights reserved
"""
import importlib.util
import sys
from pathlib import Path

ALAT = Path(__file__).resolve().parent


def mesin():
    """Pakai ulang pembersih dan pemecah teks dari siap-zerogpt.py agar hasil konsisten."""
    spec = importlib.util.spec_from_file_location("siap_zerogpt", ALAT / "siap-zerogpt.py")
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def main():
    if len(sys.argv) < 2:
        print("Pakai: python -I -X utf8 alat/siap-plagiat.py \"<artikel.txt>\" [\"<artikel lain.txt>\" ...]")
        sys.exit(2)
    m = mesin()
    banyak = len(sys.argv) > 2
    bagian, isi = [], []
    for arg in sys.argv[1:]:
        p = Path(arg)
        if not p.is_file():
            print("GAGAL: berkas '%s' tidak ada." % p)
            sys.exit(2)
        try:
            raw = p.read_text(encoding="utf8")
        except UnicodeDecodeError as e:
            print("GAGAL: '%s' bukan UTF-8 (byte tidak sah di posisi %d)." % (p.name, e.start))
            sys.exit(2)
        potongan = m.pecah(m.bersihkan(raw))
        if not potongan:
            print("GAGAL: artikel '%s' kosong." % p.name)
            sys.exit(2)
        for i, b in enumerate(potongan, 1):
            if banyak:
                label = "ARTIKEL: %s (bagian %d/%d)\n\n" % (p.stem, i, len(potongan))
            else:
                label = ("BAGIAN %d/%d\n\n" % (i, len(potongan))) if len(potongan) > 1 else ""
            isi.append(label + b)
            bagian.append(b)
    out = Path(sys.argv[1]).parent / "payload-plagiat.txt"
    out.write_text(("\n\n=====\n\n").join(isi) + "\n", encoding="utf8")
    print("OK: %s (%d bagian, karakter terpanjang %d)" % (out, len(bagian), max(len(b) for b in bagian)))
    print()
    print("=" * 60)
    print("TUGAS OPERATOR (manusia) — ikuti langkah berikut:")
    print("=" * 60)
    print("1. Buka https://justdone.com/plagiarism-checker dan masuk dengan akun JustDone.")
    print("2. Buka berkas: %s" % out)
    if banyak:
        print("3. Berkas berisi %d bagian, dipisah baris =====, tiap bagian bertanda nama ARTIKEL." % len(bagian))
        print("   Tempel atau unggah satu bagian, jalankan cek plagiarisme, catat persentase dan sumber yang ditandai.")
        print("4. Ulangi untuk bagian berikutnya sampai semua artikel terperiksa.")
        print("5. Laporkan ke agent: nama artikel + persentase + sumber yang ditandai, contoh:")
        print("   \"salimah-catering-blitar: Plagiarisme 0%.\" atau \"Plagiarisme 4%, 2 sumber: <URL>.\"")
    elif len(bagian) > 1:
        print("3. Tempel atau unggah isi BAGIAN 1/%d (sebelum baris =====), jalankan cek plagiarisme," % len(bagian))
        print("   catat persentase dan sumber yang ditandai.")
        print("4. Ulangi untuk tiap bagian berikutnya (BAGIAN 2/%d, dst)." % len(bagian))
        print("5. Laporkan ke agent: persentase + sumber yang ditandai tiap bagian, contoh:")
        print("   \"Bagian 1: 0%. Bagian 2: 0%.\"")
    else:
        print("3. Tempel atau unggah seluruh isi berkas itu, jalankan cek plagiarisme,")
        print("   catat persentase dan sumber yang ditandai.")
        print("4. Laporkan ke agent: persentase + sumber yang ditandai, contoh:")
        print("   \"Plagiarisme 0%.\" atau \"Plagiarisme 4%, 2 sumber: <URL>.\"")
    print()
    print("Sebelum operator melapor, blok Plagiarisme di LAPORAN diisi MENUNGGU OPERATOR")
    print("dan artikel belum boleh dinyatakan final.")


if __name__ == "__main__":
    main()
