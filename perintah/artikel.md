Kerjakan artikel SEO satu klien untuk satu bulan dengan DCI SEO Auditor.

Argumen dari operator: {{ARGUMEN}}

Cara membaca argumen:
- Kata terakhir adalah nama bulan. Bila kata terakhir berupa angka 4 digit, itu tahun dan nama bulan adalah kata sebelumnya.
- Semua kata di depannya adalah nama perusahaan (boleh lebih dari satu kata).
- Argumen kosong atau tidak bisa dibaca: tanyakan ke operator, jangan menebak.
- Contoh: `Salimah Catering November` berarti klien "Salimah Catering", bulan "November". `Salimah Catering November 2026` menambahkan tahun.

Lokasi project: folder yang memuat `AGENT.md` dan `alat/` (root repo). Jalankan semua perintah dari folder itu. Bila agent tidak berada di sana, pindah dulu atau minta operator membuka folder yang benar.

Skill tidak wajib. Semua aturan ada di repo. Bila agent memiliki skill pelengkap (antislop-copywriting, blog-rewrite, blog-seo-check, verification-before-completion), boleh dipakai, tetapi jangan mengunduh skill dan jangan berhenti bila tidak ada.

Langkah kerja:
1. Baca `aturan/INTI.md` (ringkasan satu halaman, jalur utama). Buka `AGENT.md` dan `aturan/kerja-tanpa-skill.md` hanya bagian yang dibutuhkan, bukan seluruhnya.
2. Ikuti `AGENT.md` Section 10 (Mode Pintasan) sampai selesai. Pipeline ada di Section 4, checklist di Section 5, ZeroGPT di Section 6, format laporan di Section 7, aturan konten lengkap di Section 11.
3. Sebelum audit apa pun, jalankan Gerbang Status: `{{PYTHON}} -I alat/cek-status.py "klien/<Klien>/artikel/<YYYY Bulan>"`. Proses hanya draft `BARU` dan `LANJUTKAN`. Draft `SELESAI`, `MENUNGGU`, `BERUBAH`, `TANPA-CATATAN`, dan `RUSAK` tidak boleh disentuh.
4. Audit draft mentah dengan `{{PYTHON}} -I -X utf8 alat/cek-artikel.py "<draft>" --draft`. Daftar TEMUAN-nya menjadi bahan humanize.
4b. ZeroGPT draf dulu (semua klien): `{{PYTHON}} -I -X utf8 alat/siap-zerogpt.py "<draf 1>" "<draf 2>" ...`, catat ledger (Humanize `-`, ZeroGPT `MENUNGGU OPERATOR (draf)`), serahkan blok TUGAS OPERATOR, lalu berhenti. Setelah operator melapor: draf di bawah 10% AI melewati humanize (salin jadi `- Humanized.txt`, perbaiki hanya temuan audit, gerbang dengan `--tanpa-humanize`); draf 10% atau lebih humanize penuh lalu ZeroGPT final. Rincian: `AGENT.md` Tahap 2b.
5. Setelah humanize (atau setelah perbaikan temuan pada jalur draf di bawah 10%), jalankan Gerbang Kualitas (tanpa berkas meta; judul SEO, deskripsi, dan slug dibuat AIPuffer di WordPress): `{{PYTHON}} -I -X utf8 alat/cek-artikel.py "<artikel>"`. Perbaiki semua bagian FAIL sekaligus dalam satu edit lalu jalankan ulang, maksimal 2 putaran (masih FAIL: berhenti dan lapor sisa FAIL ke operator). Ejaan dicek sekali di gerbang ini (lihat WARN "kata di luar kamus"), jangan memeriksa ejaan atau membaca ulang artikel sebelumnya. Jangan rombak keseluruhan.
5b. Plagiarisme lewat JustDone (operator): setelah gerbang 0 FAIL, `{{PYTHON}} -I -X utf8 alat/siap-plagiat.py "<artikel Humanized>"`, catat `Plagiarisme: MENUNGGU OPERATOR` di blok laporan `LAPORAN.md`, salin blok TUGAS OPERATOR, lalu berhenti menunggu laporan operator. Rincian: `AGENT.md` Section 6.
6. Draft asli tidak boleh ditimpa. Ledger dan laporan ditulis ke `LAPORAN.md` folder bulan klien, bukan ke `AGENT.md`. Hash ledger disalin dari keluaran skrip, tidak dihitung manual.
7. Jangan menyatakan artikel lulus sebelum gerbang kualitas terbaru menunjukkan `0 FAIL` pada berkas terbaru.
8. Akhiri dengan laporan ringkas di chat: status setiap draft (termasuk yang dilewati), tabel artikel yang diproses, temuan yang butuh keputusan, dan status plagiarisme.
