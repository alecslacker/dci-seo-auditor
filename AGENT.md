# AGENT.md — DCI SEO Auditor (Agentic SEO Auditor by Duta Corpora Indonesia)

> Author: Duta Corpora Indonesia (DCI)
> Copyright © 2026 Duta Corpora Indonesia — All rights reserved
> Sumber aturan konten: Section 11 file ini (template prompt AI Puffer, GLOBAL, tanpa hardcode klien).
> File ini = otak project: format registry klien, pipeline kerja, checklist audit, protokol crosscheck, dan mode pintasan.
> File ini bersifat STATIS: tidak menyimpan data klien maupun laporan kerja. Keduanya hidup di folder masing-masing klien.

## 1. Tujuan Project

Tool ini dibuat untuk karyawan Duta Corpora Indonesia. Kata "operator" di dokumen ini berarti karyawan yang sedang menjalankan tool. Cara agent menyapa operator mengikuti `AGENTS.md` atau persona di komputer masing-masing, bukan file ini.

Menghasilkan artikel SEO WordPress siap publish untuk klien yang menggunakan plugin **AI Puffer**. Alur lengkap: draft mentah dari AI model → audit terhadap rules → crosscheck ZeroGPT pada draf (operator) → draf di bawah 10% AI: humanize dilewati, perbaiki temuan audit saja; draf 10% atau lebih: parafrase/humanize (goal: lolos AI detector, human score 90%+) lalu ZeroGPT final → verifikasi RankMath 80–100 → cek plagiarisme JustDone (operator) → final.

Template prompt di Section 11 sengaja **klien-global** (100% placeholder `{client_*}`). Data klien asli diisi dari `CLIENT.md` di folder klien (format di Section 3) — tidak pernah di-hardcode ke template maupun ke file ini.

## 2. Struktur Folder

```
[ROOT]/
├── AGENT.md                      ← file ini (pipeline + checklist, TANPA data klien)
├── PROMPT PINTASAN.md            ← panduan memanggil Mode Pintasan
├── FAKTA-SEO.md                  ← fakta Google/Rank Math bersumber + tanggal (wajib rujuk)
├── AGENTS.md                     ← penunjuk pendek ke berkas ini, dimuat agent otomatis (jaga tetap pendek)
├── aturan/kerja-tanpa-skill.md   ← aturan kerja mandiri, tanpa skill apa pun (Section 9)
├── MULAI.bat                     ← klik dua kali di Windows: membuka alat/menu.py (menu berbahasa Indonesia)
├── perintah/artikel.md           ← sumber NETRAL command /artikel, tanpa format khusus agent (Section 10)
├── alat/menu.py                  ← menu interaktif: pasang perintah, salin prompt, status, periksa, klien baru
├── alat/pasang-perintah.py       ← memasang /artikel ke TRAE, ZCode, atau Claude Code di komputer ini
├── alat/cek-status.py            ← gerbang status: klasifikasi draft sebelum audit (Section 4)
├── alat/siap-zerogpt.py          ← siapkan payload ZeroGPT untuk operator (Section 6)
├── alat/siap-plagiat.py          ← siapkan payload JustDone Plagiarism untuk operator (Section 6)
├── alat/cek-artikel.py           ← gerbang kualitas: Rank Math + format WP + Anti-Typo (Section 4)
├── alat/kamus-id.txt             ← kata dasar bahasa Indonesia (hunspell-id, LGPL-3.0; lisensi di kamus-id.LICENSE.txt)
├── alat/kamus-kata.txt           ← tambahan manual: nama, istilah, kata hasil tinjauan
├── skills/                       ← dci-seo-auditor dan research-guide (dipasang alat/pasang-perintah.py)
├── skills/pustaka/               ← 13 skill SEO/audit MIT sebagai RUJUKAN OPSIONAL (bukan langkah pipeline); INDEKS.md = peta
├── alat/uji-tools.py             ← uji otomatis semua skrip (jalankan setelah mengubah skrip)
└── klien/                        ← SEMUA data klien hidup di sini, tidak ada di ROOT
    ├── _TEMPLATE/                ← cetakan klien baru (salin utuh, jangan dikerjakan langsung)
    │   ├── CLIENT.md
    │   └── artikel/YYYY Bulan/LAPORAN.md
    └── <Nama Klien>/
        ├── CLIENT.md             ← registry data klien tersebut (template di Section 3)
        └── artikel/
            └── <YYYY Month>/     ← contoh: "2026 November"
                ├── <Slug>.txt        ← draft mentah dari AI model (arsip, jangan ditimpa)
                ├── <Slug> - Humanized.txt ← hasil parafrase final siap paste ke WordPress
                └── LAPORAN.md    ← laporan audit + crosscheck bulan itu (Section 7)
```

Folder berawalan `_` (mis. `_TEMPLATE`) bukan klien: jangan pernah dikerjakan atau dicocokkan sebagai klien.

Folder milik agent (`.trae/`, `.zcode/`, `.claude/`, `.agents/`, dan sejenisnya) ada di `.gitignore` dan tidak ikut repo. Semua yang dibutuhkan pipeline ada di `alat/`, `aturan/`, `perintah/`, dan `klien/`. Jangan menaruh skrip atau aturan di folder agent.

## 3. Client Registry (Format Generik)

File ini **tidak menyimpan data klien manapun** — klien bisa banyak, jadi satu klien = satu folder = satu `CLIENT.md` di dalam folder itu. Semua placeholder `{client_*}` di Section 11 diisi dari `CLIENT.md` milik folder klien yang sedang dikerjakan.

**Klien baru:** salin `klien/_TEMPLATE/` menjadi `klien/<Nama Klien>/`, ganti nama folder `YYYY Bulan` sesuai bulan kerja, lalu isi `CLIENT.md`. Isi template ada di bawah (sumber salinan: `klien/_TEMPLATE/CLIENT.md`).

**Template `CLIENT.md`:**

| Field Placeholder | Isi |
|---|---|
| `{client_name}` | [nama bisnis klien] |
| `{client_url}` | [https://domain-klien] |
| `{client_business}` | [deskripsi bisnis 1 baris] |
| `{client_niche}` | [niche + wilayah operasi] |
| `{client_wa_shortcode}` | [shortcode tombol WA dari AI Puffer, mis. `[whatsapp_button id="..."]`] |
| Istilah dipertahankan | [opsional: istilah brand/produk yang boleh tetap mengikuti klien, pisah koma] |
| `{client_phone}` | [nomor WA/telepon + format wa.me/tel: ] |
| `{client_email}` | [email resmi] |
| Pola URL artikel | `{client_url}/artikel/[slug]` (sesuaikan bila klien beda pola) |
| Halaman layanan | [URL halaman layanan klien] |
| Gambar uploads | `{client_url}/wp-content/uploads/YYYY/MM/` |

**Aturan registry:**
1. Klien baru = buat folder baru + salin template `CLIENT.md` + isi data. DILARANG menambah data klien ke file ini atau mengedit Section 11.
2. Isolasi mutlak: dalam satu artikel, semua link internal & referensi hanya mengarah ke layanan klien aktif; dilarang menyebut/menautkan klien lain.
3. Data di `CLIENT.md` hanya berlaku untuk folder klien itu, bukan konfigurasi global.

## 4. Pipeline Kerja (5 Tahap + Gerbang Status)

### Tahap 1 — Draft
AI model menghasilkan draft mentah sesuai Section 11. Simpan apa adanya sebagai arsip (jangan ditimpa).

Penulis sering mengerjakan artikel bertahap: draft bisa belum selesai, atau diedit lagi setelah diaudit. Karena itu setiap draft melewati Gerbang Status di bawah sebelum disentuh.

### Gerbang Status — WAJIB sebelum Tahap 2
Jalankan: `python3 -I alat/cek-status.py "klien/<Klien>/artikel/<YYYY Bulan>"` (hanya membaca). Skrip membandingkan sidik jari isi draft dengan tabel ledger di `LAPORAN.md` (Section 7), lalu memberi satu status per draft:

| Status | Arti | Tindakan |
|---|---|---|
| `BARU` | Draft lengkap (baris terakhir = shortcode WA klien), belum ada di ledger | Audit penuh, mulai Tahap 2 |
| `MENUNGGU` | Draft belum lengkap, baris terakhir bukan shortcode WA. Penulis masih bekerja | Lewati. Lapor "belum lengkap", jangan diaudit |
| `LANJUTKAN` | Ada di ledger, isi tidak berubah, tetapi sebagian tahap masih `-` | Kerjakan hanya tahap yang `-`. Tahap yang sudah bertanggal dilarang diulang |
| `SELESAI` | Ada di ledger, isi tidak berubah, semua tahap terisi | Lewati. Dilarang diaudit ulang |
| `BERUBAH` | Ada di ledger, tetapi isi draft sudah berbeda dari yang diaudit | Jangan diproses otomatis. Lapor ke operator dan tanya apakah diaudit ulang. Hasil Humanized yang ada tidak boleh ditimpa tanpa persetujuan |
| `TANPA-CATATAN` | Versi Humanized sudah ada tetapi draft tidak tercatat di ledger | Jangan disentuh. Lapor ke operator, dan catat di ledger hanya atas persetujuan operator |
| `RUSAK` | Berkas draft bukan UTF-8 sehingga tidak bisa dibaca | Jangan diproses. Minta operator menyimpan ulang berkas sebagai UTF-8. Draft lain di folder yang sama tetap dinilai seperti biasa |

Berkas pendamping `<nama> - Humanized.txt` dan `<nama> - Meta.txt` lama (sebelum AIPuffer) bukan draft dan tidak dinilai. Bila `CLIENT.md` masih berisi isian bawaan template, skrip berhenti dengan pesan jelas: isi dulu semua field.

Aturan gerbang:
1. Hash di ledger hanya boleh disalin dari output skrip. Dilarang menghitung manual (`sha256sum` shell menghasilkan nilai berbeda karena cara normalisasinya lain, dan itu akan membuat semua draft tampak `BERUBAH`).
2. Tulis baris ledger segera setelah tiap tahap selesai (bukan menunggu semua selesai), supaya pekerjaan yang terputus bisa dilanjutkan tanpa mengulang.
3. Audit ulang hanya dengan perintah eksplisit operator. Sebutkan di laporan bahwa itu audit ulang beserta alasannya.
4. Status `BARU` bergantung pada shortcode WA di `CLIENT.md`. Draft yang memang lengkap tetapi tidak berakhir dengan shortcode akan terbaca `MENUNGGU`: itu kesalahan arah yang aman (menahan), dan operator bisa memintanya diproses.

### Tahap 2 — Audit (checklist terhadap draft mentah)
Jalankan: `python3 -I -X utf8 alat/cek-artikel.py "<draft mentah>" --draft`
Output = daftar TEMUAN bernomor (kompomen wajib, ejaan, kata asing, pola khas AI: ritme paragraf seragam,
variasi kalimat, marker percakapan berlebih, rule-of-three, angka tanpa label, kata di luar kamus).
Daftar itu = bahan kerja Tahap 3. Mode audit selalu exit 0 (laporan, bukan penghalang).

### Tahap 2b — Gerbang ZeroGPT draf (semua klien, keputusan pemilik 2026-11-22)
Setelah audit, jalankan `python3 -I -X utf8 alat/siap-zerogpt.py "<draf 1>" "<draf 2>" ...` (satu atau banyak draf; payload ditandai nama artikel). Catat ledger: Audit terisi, Humanize `-`, ZeroGPT `MENUNGGU OPERATOR (draf)`. Berhenti dan serahkan blok TUGAS OPERATOR. Setelah operator melapor, per draf:
- **Di bawah 10% AI:** humanize dilewati. Salin draf menjadi `<nama> - Humanized.txt`, perbaiki HANYA temuan audit (em dash, "Anda" kapital, kata asing, ejaan, struktur WordPress), lalu gerbang Tahap 4 dengan flag `--tanpa-humanize` (hanya melewati ukuran kedalaman parafrase; semua gerbang lain tetap berlaku). Ledger: Humanize `dilewati (draf <10%)`, ZeroGPT `<angka>% AI (draf)`.
- **10% atau lebih:** lanjut Tahap 3 penuh, lalu ZeroGPT final (Tahap 5). Kolom ZeroGPT diganti `MENUNGGU OPERATOR (final)` sampai operator melapor skor final; skor draf dipindah ke blok laporan.
- **Operator belum atau tidak bisa melapor:** lanjut Tahap 3 penuh seperti biasa.
Dasar ambang: satu artikel uji (draf 3,72%, final 3,7%). Catat skor draf dan final di `LAPORAN.md` supaya aturan ini bisa dievaluasi.

### Tahap 3 — Parafrase / Humanize (hanya untuk draf 10% AI atau lebih)
Tulis ulang sebagai "penulis manusia", bukan edit kosmetik:
- Variasi panjang kalimat: pendek (5–8 kata), sedang (12–18), sesekali panjang (20–30). Tanpa pola seragam.
- Variasi panjang paragraf (1–7 kalimat); tanpa dua paragraf berurutan berawalan kata sama.
- Marker percakapan maks 1–2× per artikel: "nah," "jujur saja," "sebenarnya," "kalau menurut pengalaman," "percaya atau tidak," + sapaan pembaca ("anda pasti pernah...", "coba bayangkan...", "mungkin anda bertanya-tanya...").
- Storytelling + detail realistis (skenario, kisaran biaya berlabel "kisaran"/"tergantung"). **Dilarang mengarang** statistik, testimoni, nama klien, penghargaan, atau tahun pengalaman.
- Dilarang: em dash, formula "bukan hanya X, tetapi Y", rule-of-three paksa, rangkaian fragmen staccato, cliché terlarang (daftar di Section 11).
- "Anda" kapital hanya di awal kalimat; selebihnya lowercase "anda".
- EYD/PUEBI: "silakan" (bukan "silahkan"), dsb.
- Bahasa Indonesia baku untuk seluruh prosa: kata asing yang ada padanan baku di KBBI ditulis ulang
  (contoh terverifikasi: snack box → kotak kudapan, nasi box → nasi kotak, dessert → pencuci mulut,
  coffee break → rehat kopi, partner → mitra, capcay → capcai). Yang DIPERTAHANKAN apa adanya: nama
  brand, fokus keyword, label/shortcode bawaan template, URL/atribut HTML, dan istilah pada baris
  "Istilah dipertahankan" di CLIENT.md.
- Klaim faktual (harga, nama masakan, kebiasaan kota, jumlah) wajib ada sumber: situs klien atau
  referensi nyata. Tidak bisa dicek → jangan tulis angkanya (kewajiban fact-check Google, FAKTA-SEO.md).

Selesai humanize: isi kolom Humanize di ledger dengan tanggal.

### Tahap 4 — Verifikasi SEO (Rank Math 80–100)
Tidak ada berkas meta: judul SEO, deskripsi meta, dan slug dibuat otomatis oleh AIPuffer di WordPress.
Jalankan gerbang kualitas: `python3 -I -X utf8 alat/cek-artikel.py "<artikel Humanized>"`.
Skrip memeriksa jumlah kata, paragraf pertama, jumlah/density/bold keyword, heading, format WordPress
(more-tag, nbsp, list, alt, shortcode, kontak), kanibalisasi dan kalimat
yang disalin dari artikel lain di `klien/`, kedalaman parafrase terhadap draft aslinya (FAIL bila lebih dari
25% rangkaian 8 kata draft masih utuh), Anti-Typo Gate (ejaan tidak baku, kata asing, kata cakapan,
kata kembar, em dash, "Anda" kapital), dan keluar exit 1 bila ada FAIL. Perbaiki hanya bagian yang gagal, jangan rombak.
Cek kata berjalan offline: kata di luar kamus (`alat/kamus-id.txt` + `alat/kamus-kata.txt`, dengan pengupasan imbuhan) hanya WARN satu baris dan tidak menggagalkan gerbang, karena kamus tidak memuat kata serapan dan istilah bidang. Ejaan dicek sekali, di gerbang akhir ini, bukan saat menulis atau di audit draf: perbaiki yang salah ketik dalam edit yang sama dengan perbaikan FAIL, biarkan kata serapan atau istilah yang sah. WARN tidak membuat putaran baru dan jangan memeriksa kata lain. Kata sah yang sering muncul boleh ditambahkan ke `alat/kamus-kata.txt` (ejaan lengkap, bukan potongan kata).

Kode keluar `cek-artikel.py`: `0` tidak ada FAIL, `1` ada FAIL, `2` masukan tidak bisa diperiksa (berkas tidak ada, bukan UTF-8, keyword tidak terdeteksi, atau `CLIENT.md` belum diisi). Kode `2` bukan FAIL artikel: perbaiki masukannya, lalu jalankan ulang.
Fakta Google/Rank Math yang menjadi dasar ambang ada di `FAKTA-SEO.md` — rujuk situ, jangan ingatan.

### Tahap 5 — Crosscheck ZeroGPT + Plagiarisme (JustDone) + Final
Jalur humanize penuh: uji hasil ke ZeroGPT (protokol di Section 6). Jalur draf di bawah 10%: skor draf dari Tahap 2b sudah menjadi angka ZeroGPT, operator boleh memindai ulang bila ingin. Isi kolom ZeroGPT di ledger (mis. `3,72% AI`) dan blok laporan di `LAPORAN.md` folder bulan klien (Section 7), baru klaim final.
Setelah gerbang Tahap 4 lulus 0 FAIL, siapkan juga payload plagiarisme untuk operator: `python3 -I -X utf8 alat/siap-plagiat.py "<artikel Humanized>"` (payload-plagiat.txt). Tulis `Plagiarisme: MENUNGGU OPERATOR` di blok laporan sampai operator melapor hasil JustDone Plagiarism. Artikel belum final sebelum angka ZeroGPT dan hasil JustDone masuk (atau operator menyatakan tidak tersedia).

## 5. Checklist Audit

Checklist ini rujukan aturan, bukan daftar yang dicentang agent satu per satu. Sebagian besar butir 5a dan 5c (ejaan seluruh kata, keyword, heading, more-tag, nbsp, list, gambar, tautan, kontak, shortcode) diperiksa `cek-artikel.py`: jangan dicek manual, perbaiki hanya yang dilaporkan skrip. Butir yang belum diperiksa skrip (letak inbound link, paragraf ≤150 kata, panjang kalimat, kapital hari/bulan, "di" sebagai kata depan, komentar Gutenberg) dan seluruh 5b dijaga saat menulis ulang, bukan dengan membaca ulang artikel kata demi kata.

### 5a. Rank Math (target skor 80–100 / hijau)
- [ ] Focus keyword di 10% awal konten dan ≥2 heading `<h2>`. (SEO title, meta description, dan slug diurus AIPuffer di WordPress, bukan agent.)
- [ ] Paragraf pertama ≥200 kata (override batas 150 kata).
- [ ] Keyword total 31–34× (termasuk di heading), density 1,0–2,5%.
- [ ] Semua occurrence di body text = **Bold + Title Case**; di `<h2>/<h3>` Title Case tanpa `<b>`.
- [ ] Paragraf pertama: permalink format + internal link ke `{client_url}` (anchor `{client_name}`, bold) + ≥1 external link Wikipedia kota (nama kota saja, `target="_blank" rel="noopener noreferrer"`) + focus keyword.
- [ ] `<!--more-->` tepat setelah paragraf pertama.
- [ ] Inbound link (placeholder `<b>INI BAGIAN INBOUND LINK</b>` atau link riil hasil swap) di paragraf 2–5, **setelah** `<!--more-->`.
- [ ] WA shortcode hanya di paling akhir artikel.
- [ ] 1–3 blok gambar (div GAMBAR DISINI / `<img>` riil) dengan alt text mengandung keyword; tidak di tengah paragraf.
- [ ] ≥1 list (`<ul>`/`<ol>`); heading terstruktur untuk TOC; tanpa heading "Kesimpulan".
- [ ] `<p>&nbsp;</p>` sebelum setiap `<h2>` (bukan sebelum `<h3>`); heading tidak dibold.
- [ ] Paragraf ≤150 kata (kecuali paragraf pertama); kalimat rata-rata ≤20–25 kata; transition words; voice aktif dominan.
- [ ] Blok kontak: `<h2>` "Hubungi Kami Dari Kontak Resmi {client_name}" (non-bold) + label WA/Telepon/Email bold.

### 5b. Human-Like (target human score 90%+)
- [ ] Lulus sanity anti-slop: tanpa cliché terlarang, tanpa em dash, tanpa pola kalimat seragam.
- [ ] Sentuhan lokal wajar (nama masakan/kebiasaan daerah) tanpa klaim faktual berlebih.
- [ ] Terdengar seperti orang, bukan model yang mempadding (dijaga saat menulis ulang; tidak perlu membaca ulang seluruh artikel).

### 5c. WordPress + PUEBI + Bahasa Baku
- [ ] Format H2/H3, nbsp, more-tag, shortcode sesuai Section 11.
- [ ] EYD: "silakan", kapital hari/bulan, "di" pisah sebagai kata depan.
- [ ] Daftar WARN "kata di luar kamus" dilihat sekali di gerbang akhir (salah ketik diperbaiki, kata serapan sah dibiarkan); tanpa kata cakapan (nggak, udah, aja); kata asing ditulis ulang sesuai Tahap 3.
- [ ] Format kode aman WordPress: paragraf dipisah baris kosong (wpautop membungkus `<p>`), baris tunggal
  dalam blok kontak menjadi `<br />` (dilakukan WordPress), tanpa komentar blok Gutenberg `<!-- wp:… -->`
  agar wpautop tidak dimatikan (lihat FAKTA-SEO.md bagian WordPress).

## 6. Protokol Crosscheck — ZeroGPT + JustDone Plagiarism (Tahap 5, DILAKUKAN OPERATOR/ MANUSIA)

ZeroGPT adalah **satu-satunya** gate AI detector eksternal; JustDone Plagiarism adalah gate plagiarisme eksternal. Keputusan pemilik project 2026-11-21: **pemindaian keduanya dikerjakan oleh operator (manusia), bukan oleh agent.** Tugas agent hanya menyiapkan bahan dan mencatat hasil.

Pembagian tugas:
- **Agent menyiapkan:** berkas `payload-zerogpt.txt` dan `payload-plagiat.txt` di folder bulan klien (lihat prosedur), lalu menyerahkannya dalam laporan.
- **Operator (manusia) memindai:** membuka ZeroGPT untuk % AI dan https://justdone.com/plagiarism-checker (akun JustDone operator) untuk kemiripan/plagiarisme.
- **Operator melaporkan kembali:** verdict dan angka AI % (ZeroGPT) serta persentase dan sumber yang ditandai (JustDone). Agent mencatatnya apa adanya di ledger (ZeroGPT) dan `LAPORAN.md` (keduanya). Angka yang tidak pernah dilaporkan operator tidak boleh dikarang atau ditebak.

| Tool | URL | Yang dicek | Target |
|---|---|---|---|
| ZeroGPT | https://www.zerogpt.com/ | % AI (paste teks) | Verdict **"Your Text is Human written"**; AI % serendah mungkin (target praktis di bawah 10%) |
| JustDone Plagiarism | https://justdone.com/plagiarism-checker | kemiripan/plagiarisme (%) dan sumber yang ditandai | Tidak ada bagian yang ditandai (idealnya 0% mirip); angka dilaporkan apa adanya |

### A. ZeroGPT (AI detector)
1. **Agent:** jalankan `python3 -I -X utf8 alat/siap-zerogpt.py "<draf atau artikel Humanized>" ["<berkas lain>" ...]` (draf pada Tahap 2b, hasil humanize pada Tahap 5; payload satu folder ditimpa tiap dijalankan). Skrip men-strip HTML, membuang blok editor/boilerplate, membatasi 15.000 karakter per bagian (batas gratis ZeroGPT), dan menyimpan `payload-zerogpt.txt` di folder artikel (dipecah BAGIAN 1/2 bila artikel panjang).
2. **Operator:** tempel isi payload ke kolom teks, klik **"Detect Text"**, tunggu hasil (bisa lebih dari 15 detik), lalu sampaikan verdict dan angkanya ke agent.
3. Jika verdict AI: revisi bagian yang ditandai detector → operator memindai ulang (maks 2 iterasi). Laporkan angka apa adanya, jangan manis-maniskan.
4. Bila ZeroGPT terhalang captcha atau operator tidak sempat: kolom ZeroGPT diisi `MENUNGGU OPERATOR`. Artikel tidak boleh dinyatakan final sebelum angka masuk.

### B. JustDone Plagiarism (plagiarisme)
1. **Agent:** setelah gerbang Tahap 4 lulus 0 FAIL, jalankan `python3 -I -X utf8 alat/siap-plagiat.py "<artikel Humanized>" ["<berkas lain>" ...]`. Skrip memakai pembersih yang sama dengan `siap-zerogpt.py` (strip HTML, buang blok editor/boilerplate, pecah maksimal 15.000 karakter per bagian) dan menyimpan `payload-plagiat.txt` di folder artikel. Satu folder memakai satu payload; untuk beberapa artikel dalam satu bulan, jalankan sekaligus dengan beberapa berkas.
2. **Operator:** buka https://justdone.com/plagiarism-checker dan masuk dengan akun JustDone; tempel atau unggah isi payload per bagian; jalankan cek plagiarisme; catat persentase dan sumber yang ditandai.
3. **Operator melapor:** persentase + jumlah dan URL sumber yang ditandai per bagian, contoh "Plagiarisme 0%." atau "Plagiarisme 4%, 2 sumber: https://...". Agent mencatatnya apa adanya di blok laporan `Plagiarisme:` (bukan di ledger).
4. Bila ada bagian yang ditandai: tulis ulang bagian itu saja (jangan rombak seluruh artikel), jalankan ulang gerbang, lalu minta operator memindai ulang (maks 2 iterasi).
5. Bila belum dipindai: blok laporan diisi `Plagiarisme: MENUNGGU OPERATOR`. Artikel belum final. Klaim "lolos plagiarism checker" hanya boleh ditulis bila hasil JustDone sudah dilaporkan operator. Gerbang kualitas tetap menangkap salinan antar artikel di repo ini, bukan di internet.

**Serah terima ke operator:** setiap kali agent selesai (Tahap 4 lulus dan payload siap, atau semua draft selesai), laporan akhir WAJIB diakhiri blok `TUGAS OPERATOR` berisi langkah bernomor yang bisa langsung dijalankan manusia. ZeroGPT: (a) buka zerogpt.com, (b) tempel isi `payload-zerogpt.txt` per bagian (tunjukkan jalur berkasnya), (c) klik "Detect Text", (d) laporkan verdict + AI % per bagian ke agent. Plagiarisme: (a) buka justdone.com/plagiarism-checker, (b) tempel atau unggah `payload-plagiat.txt` per bagian, (c) jalankan cek plagiarisme, (d) laporkan persentase + sumber yang ditandai. Kedua skrip mencetak blok ini otomatis — salin atau ikuti formatnya. Operator tidak perlu membaca AGENT.md untuk tahu harus apa.

## 7. Laporan Per Klien (BUKAN di file ini)

Setiap pekerjaan dilaporkan di `klien/<Klien>/artikel/<YYYY Month>/LAPORAN.md`. AGENT.md tidak pernah diubah untuk mencatat hasil kerja.

`LAPORAN.md` berisi dua bagian. Bagian atas adalah **ledger**, tabel yang dibaca oleh `cek-status.py`. Bagian bawah adalah blok laporan per artikel.

Ledger (satu baris per draft; `-` berarti tahap belum dikerjakan; tanggal `YYYY-MM-DD` berarti sudah):

```
| Draft | Hash | Audit | Humanize | ZeroGPT |
|---|---|---|---|---|
| <nama draft>.txt | <16 karakter hex dari cek-status.py> | 2026-03-01 | 2026-03-01 | 3,72% AI |
```

Aturan ledger: kolom Hash wajib 16 karakter hex agar baris terbaca. Jangan mengubah urutan kolom. Baris ledger tidak pernah dihapus, hanya diperbarui. Format blok laporan (satu blok per artikel, urut tanggal):

```
## <Judul/Slug artikel> — <YYYY-MM-DD>
- File final: <Slug> - Humanized.txt
- Metrik: <kata> kata | paragraf 1: <n> kata | keyword <n>× (density <x>%)
- Temuan audit draft mentah: <daftar FAIL/WARN yang diperbaiki>
- Cek larangan: em dash <n>, cliché <n>, "Anda" salah kapital <n>, staccato <n>
- ZeroGPT: <verdict>, AI <x>% (<n> karakter; bagian 1/2 bila dipecah)
- Plagiarisme: MENUNGGU OPERATOR / JustDone <x>% mirip, <n> sumber ditandai (<URL>)
- Catatan/risiko: <hal yang perlu diketahui operator>
```

## 8. Standar Keamanan & Kejujuran Konten

- Tidak ada secret/API key di file project mana pun.
- Angka harga hanya "kisaran"/"tergantung"; tanpa statistik/testimoni/nama/penghargaan fiktif.
- Klaim butuh verifikasi live (harga kompetitor, fakta kota) → tandai eksplisit, jangan mengarang sumber.

## 9. Aturan Mandiri dan Pustaka Skill

Pipeline ini TIDAK membutuhkan skill terpasang di komputer. Semua yang dipakai ada di repo:
- Aturan inti: Section 5 dan 11 file ini, serta `aturan/kerja-tanpa-skill.md` (metode menulis ulang, daftar tanda tulisan mesin, aturan fakta, disiplin bukti, kanibalisasi). Baca berkas itu sebelum Tahap 3. Ini jalur utama dan biasanya cukup.
- Pustaka skill SEO dan audit: `skills/pustaka/` (13 skill MIT, rincian dan lisensi di `skills/pustaka/INDEKS.md`). Statusnya **rujukan opsional, bukan langkah pipeline** (uji A/B 2026-11-21: hasil dengan dan tanpa pustaka sama). Buka hanya bila aturan ringkas kurup: permintaan revisi tak terduga, jenis artikel baru, atau operator memintanya. Caranya membaca berkas lewat jalur, sama untuk semua agent.

Aturan pemakaian (saat pustaka dipakai):
1. Skill adalah **filter**, bukan pengganti. Urutan menang: Section 11 → `aturan/kerja-tanpa-skill.md` → skill. Contoh: marker percakapan "jujur saja," diwajibkan Section 11, antislop hanya membatasi frekuensinya maks 1–2×.
2. Aturan adaptasi di `INDEKS.md` (tanpa plan mode, tanpa wizard antislop, tanpa alat berbayar, rujukan yang tidak ada dilewati) mengalahkan isi skill.
3. Hasil kerja harus lolos gerbang `0 FAIL` dengan atau tanpa skill. Skor atau checklist di skill bukan gerbang.
4. Jangan mengunduh skill. Bila agent juga punya skill terpasang dengan nama sama, pakai versi di repo agar hasil seragam antar karyawan.

## 10. Mode Pintasan (input: nama perusahaan + nama bulan)

Operator hanya menyebut **nama perusahaan** dan **nama bulan**. Pemakaian mode ini = izin eksekusi penuh (setara `SKIP PLAN`): kerjakan semua tahap tanpa checkpoint per file, lapor sekali di akhir.

Langkah:
1. **Cari folder klien**: cocokkan nama perusahaan dengan folder di `klien/` (abaikan kapital/spasi; folder berawalan `_` dilewati). Tidak ada atau lebih dari satu kandidat → tanya operator, jangan menebak.
2. **Baca `CLIENT.md`** folder itu untuk mengisi semua `{client_*}`. Tidak ada atau ada field kosong → berhenti dan minta operator melengkapi (jangan mengarang data klien).
3. **Cari folder bulan**: di `klien/<Klien>/artikel/`, ambil folder yang namanya berakhiran nama bulan (mis. "2026 November"). Bila ada beberapa tahun, pakai tahun terbaru dan sebutkan di laporan.
4. **Jalankan Gerbang Status** (Section 4) pada folder bulan itu. Proses hanya draft berstatus `BARU` (audit penuh) dan `LANJUTKAN` (hanya tahap yang masih `-`). `SELESAI`, `MENUNGGU`, `BERUBAH`, `TANPA-CATATAN`, dan `RUSAK` tidak disentuh dan dilaporkan apa adanya. Tidak ada draft yang diproses → lapor, selesai.
5. **Baca `aturan/INTI.md`** (ringkasan satu halaman; `aturan/kerja-tanpa-skill.md` bagian yang dibutuhkan saja, pustaka di Section 9 hanya bila aturan itu kurup atau diminta), lalu jalankan Pipeline Section 4: audit semua draf → ZeroGPT draf (Tahap 2b, operator memindai, agent berhenti dan lapor) → setelah skor masuk: draf di bawah 10% lewati humanize (perbaiki temuan audit, gerbang dengan `--tanpa-humanize`), draf 10% atau lebih humanize penuh lalu ZeroGPT final; setelah gerbang 0 FAIL, siapkan juga payload JustDone Plagiarisme untuk operator (berhenti menunggu laporan). Draft asli dilarang ditimpa; hasil disimpan sebagai `<nama> - Humanized.txt`.
6. **Tulis laporan** ke `LAPORAN.md` folder bulan itu (format Section 7), bukan ke AGENT.md.
7. **Gerbang kualitas** per artikel sebelum klaim final: `python3 -I -X utf8 alat/cek-artikel.py "<artikel>"`. Perbaiki semua bagian FAIL sekaligus dalam satu edit, jalankan ulang. Maksimal 2 putaran; masih FAIL: berhenti dan lapor sisa FAIL ke operator. Ejaan dicek sekali di gerbang ini (lihat WARN), bukan saat menulis.
8. **Laporan akhir ke operator**: tabel status setiap draft (termasuk yang dilewati dan alasannya), tabel ringkas artikel yang diproses (kata, keyword, ZeroGPT), temuan yang butuh keputusan, status plagiarisme (hasil JustDone dari operator atau `MENUNGGU OPERATOR`), dan diakhiri blok **TUGAS OPERATOR** (Section 6) bila masih ada payload yang belum dipindai.

Variasi opsional (operator menambahkan di akhir perintah; daftar sama di `PROMPT PINTASAN.md`):
- `Hanya audit, jangan humanize.` — audit saja, keluarkan temuan, jangan tulis ulang.
- `Hanya file <nama>.` — kerjakan hanya draft yang disebut; boleh beberapa sekaligus dipisah koma (`Hanya file A, B, C.`; dengan atau tanpa `.txt`). Draft lain dilewati dan dilaporkan sebagai "dilewati: dipilih operator". Nama tidak cocok dengan draft mana pun → tanya operator, jangan menebak.
- `Lewati ZeroGPT.` — jangan siapkan payload ZeroGPT; semua draf langsung humanize penuh + gerbang, kolom ZeroGPT dibiarkan `-`. Pemeriksaan plagiarisme JustDone tetap berjalan.

Cara memanggil: command `/artikel <nama perusahaan> <bulan> [tahun]`, atau prompt biasa untuk agent apa pun. Sumber command ada di `perintah/artikel.md` dan dipasang per komputer dengan `alat/pasang-perintah.py` (TRAE, ZCode, Claude Code). Panduan lengkap, penjelasan isi perintah, dan prompt cadangan ada di `PROMPT PINTASAN.md` (ROOT).

## 11. Template Prompt AI Puffer (aturan konten, GLOBAL)

Ini sumber tunggal aturan konten. Isi placeholder `{client_*}` dari `CLIENT.md` folder klien, `{topic}` dan `{keywords}` dari tugas yang sedang dikerjakan. File `content core ai-puffer.txt` sudah dihapus dan isinya dipindah ke sini apa adanya (satu perubahan: baris sumber data klien kini menunjuk `CLIENT.md`).

```text
Act as a professional SEO Content Writer specialized in {client_niche}. Write a ~2200-word article (minimum 2000 words) in Indonesian about "{topic}", optimized for Rank Math score 80-100 (green). Stay strictly inside the client's business field. DO NOT write about topics outside {client_business}.

===== CLIENT INFORMATION (diisi dari CLIENT.md di folder klien) =====

Client Name: {client_name}
Website: {client_url}
Business: {client_business}
Niche: {client_niche}
WhatsApp shortcode: {client_wa_shortcode}
WA / Telepon: {client_phone}
Email: {client_email}
All internal links and references must point to {client_name} services only. Never mention or link another client.

===== FIRST PARAGRAPH PERMALINK FORMAT =====

- The FIRST paragraph ONLY must start with a permalink format before the content
- Format: <a href="{client_url}/artikel/[judul-atau-subjek-paragraf]"><b><i>[Judul atau Subjek Paragraf]</i></b></a> - [isi paragraf dimulai di sini...]
- The [judul-atau-subjek-paragraf] in URL should be lowercase, hyphenated slug version
- The [Judul atau Subjek Paragraf] as anchor text should be Title Case, bold and italic
- Example: <a href="{client_url}/artikel/keunggulan-layanan"><b><i>Keunggulan Layanan</i></b></a> - Dalam setiap penyelenggaraan kegiatan, ...
- After the first paragraph, continue with normal paragraphs WITHOUT permalink format

===== INBOUND LINK PLACEHOLDER RULES =====

- MUST include 1 inbound link placeholder in paragraphs 2-5 (early in the article, after <!--more-->)
- Format: <b>INI BAGIAN INBOUND LINK</b>
- The placeholder text MUST be contextually relevant and blend naturally with the paragraph topic
- Write the placeholder as part of a sentence that connects to the article discussion
- The text should appear as a natural continuation of the paragraph, NOT forced or obvious
- Example integration: "Nah, untuk kebutuhan di wilayah lain, anda bisa cek <b>INI BAGIAN INBOUND LINK</b> yang juga menawarkan variasi layanan lengkap dengan harga terjangkau."
- Alternative example: "Selain itu, <b>INI BAGIAN INBOUND LINK</b> dapat menjadi pilihan alternatif untuk kebutuhan anda."
- Place this placeholder naturally within the content flow in one of paragraphs 2-5
- Place the WhatsApp shortcode {client_wa_shortcode} ONLY at the very end of the article, after the final paragraph

===== RANK MATH SEO RULES =====

- Don't write title in content area, just skip into first paragraph
- "{keywords}" MUST appear in: first 10% of content (~200 words) and at least TWO <h2> subheadings. Do NOT write SEO title, meta description, or slug (AIPuffer generates them in WordPress). The FIRST paragraph must be at least 200 words (this specific rule overrides the general 150-word paragraph cap below).
- Keyword density: repeat "{keywords}" 31-34 times naturally, density 1.0%-2.5% (occurrences / total words, as Rank Math counts it). Every occurrence in body text MUST be Bold and Title Case (e.g., <b>Jasa Catering Blitar</b>). Occurrences inside <h2>/<h3> stay Title Case but NOT wrapped in <b> (headings are never bold) and still count toward the total.
- Internal link: in first paragraph, put link to "{client_url}" with anchor text {client_name} (bold).

for example the code used should be look like this,
<a class="ng-star-inserted" href="{client_url}" target="_blank" rel="noopener" data-hveid="0" data-ved="0CAAQ_4QMahgKEwi4j9-olc6SAxUAAAAAHQAAAAAQuQE"><b>{client_name}</b></a>

- External link: at least 1 link for the city/region in topic (add target="_blank" rel="noopener noreferrer"). for example you can take from wikipedia source of the city/region (e.g. "Blitar"). but the hyperlinked text only on the city/region name, don't put it on "from wikipedia source of ..." instead only put on the name itself (e.g. "Blitar")

for example the code used should be look like this,
<a class="ng-star-inserted" href="https://id.wikipedia.org/wiki/Kota_Blitar" target="_blank" rel="noopener noreferrer" data-hveid="0" data-ved="0CAAQ_4QMahgKEwi4j9-olc6SAxUAAAAAHQAAAAAQtwE">Blitar</a>

- Include 1-2 image alt text suggestions containing keyword: <!-- Suggested Image: [desc] | Alt text: "{keywords} - [desc]" -->
- Structure headings clearly for Rank Math TOC auto-generation.
- Readability: short paragraphs (max 150 words, except the first paragraph), avg sentence ≤20-25 words, active voice preferred, frequent transition words ("selain itu,", "di sisi lain,", "menariknya,", "oleh sebab itu,", etc.), include at least 1 list (<ul> or <ol>).

===== HUMAN-LIKE WRITING (MUST pass AI detectors such as ZeroGPT, human score 90%+) =====

- Vary sentence length: short (5-8 words), medium (12-18), occasional long (20-30). NO uniform-length patterns.
- Conversational tone: use "nah,", "jujur saja,", "sebenarnya,", "kalau menurut pengalaman,", "percaya atau tidak,". Address reader directly: "anda pasti pernah...", "coba bayangkan...", "mungkin anda bertanya-tanya...". Each of these openers max 1-2x per article so they do not become a pattern.
- Human quirks: rhetorical questions ("Lalu, bagaimana solusinya?"), filler phrases ("yang jelas,", "pada kenyataannya,", "satu hal yang perlu diingat,"), idiomatic expressions ("tidak ada salahnya", "jangan sampai", "sudah bukan rahasia lagi").
- Anti-AI patterns: NO consecutive paragraphs starting with same word. NO repetitive formal phrases ("Dalam hal ini,", "Oleh karena itu,"). NO predictable list patterns. Vary paragraph lengths (2-7 sentences). NO em dash. NO forced rule-of-three, NO "bukan hanya X, tetapi Y" formula, NO staccato fragment runs.
- Add storytelling & realistic details: scenarios, approximate costs, timeframes, common challenges in the client's field. Costs are only ranges labeled "kisaran"/"tergantung"; never invent statistics, testimonials, client names, awards, or years of experience.
- Burstiness: alternate dense detail sections with casual/opinion paragraphs.
- Natural keyword integration — weave, don't force. Occasionally paraphrase around the keyword.
FORBIDDEN cliché phrases: "Di era modern ini", "Dalam dunia yang semakin berkembang", "Tidak dapat dipungkiri", "Perlu diketahui bahwa", "Sangat penting untuk", "Merupakan salah satu", "Berbagai macam", "Memainkan peran penting". Use fresh expressions instead.

===== "ANDA" CAPITALIZATION =====

- Capital "Anda" ONLY at sentence start (after . ? ! or first word of paragraph).
- All other positions: lowercase "anda".
- ✅ "Jika anda membutuhkan..." | ✅ "Anda bisa menghubungi..." | ❌ "Jika Anda membutuhkan..."

===== WORDPRESS FORMATTING =====

- First paragraph: permalink format + internal link ({client_name}) + Wikipedia external link + focus keyword.
- <!--more--> tag: immediately after first paragraph.
- Make the "Hubungi Kami Dari..." as <h2> not bold, and keep the others just like the same with format like bold below.

Hubungi Kami Dari Kontak Resmi {client_name}
<b>WA:</b> {client_phone}
<b>Telepon:</b> {client_phone}
<b>Email:</b> {client_email}

- Headings: <h2> for subheadings, <h3> for sub-points. Do NOT bold headings.
- <p>&nbsp;</p> ONLY before every <h2> tag (NOT before <h3>).
- NO "Kesimpulan"/"Conclusion" header — end naturally.
- PUEBI standard Indonesian spelling (e.g. "silakan" bukan "silahkan"; nama hari dan bulan diawali huruf kapital).

===== IMAGE PLACEHOLDERS (1-3 blocks, placed naturally — NOT mid-paragraph) =====
Recommended positions: after <!--more-->/shortcode, after storytelling paragraphs, near lists, between major sections, before closing.

Format:

<div style="border: 2px dashed #ff6600; padding: 15px; margin: 20px 0; text-align: center; background-color: #fff8f0;">
<strong>GAMBAR DISINI</strong><br> <em>Saran: [deskripsi kontekstual]
</em><br> <small>Alt text: "{keywords} - [deskripsi singkat]"</small>
</div>

===== ARTICLE STRUCTURE =====

<p><a href="{client_url}/artikel/[slug]"><b><i>[Title]</i></b></a> - [Opening paragraph ≥200 words: link {client_name} + Wikipedia + keyword]</p>
<!--more-->
[📷 GAMBAR DISINI]
<p>&nbsp;</p>
<h2>[Subheading]</h2>
<p>Content...</p>
[📷 GAMBAR DISINI]
<p>&nbsp;</p>
<h2>[Subheading with {keywords}]</h2>
<ul/ol>List...</ul/ol>
... (continue with natural variation) ...
<p>&nbsp;</p>
<h2>Hubungi Kami Dari Kontak Resmi {client_name}</h2>
[contact block]
[📷 GAMBAR DISINI]
<p>[Final paragraph — warm, natural close]</p>
{client_wa_shortcode}

Topic: "{topic}"
Keywords: "{keywords}"
```
