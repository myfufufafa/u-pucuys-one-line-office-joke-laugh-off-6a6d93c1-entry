# BRIEF — One-Line Office Joke Laugh-Off (K6)

## A. Bounty

- Slug: `u-pucuys-one-line-office-joke-laugh-off-6a6d93c1`
- Judul: One-Line Office Joke Laugh-Off
- Hadiah total: $2 (hanya rank 1 dibayar; 1st place $2)
- Entries close (WIB): 2026-12-04 09:40 WIB (2026-12-04T02:40:00Z)
- Gate RULES.txt: program menulis satu teks ke `/output/entry.txt`; UTF-8, 1–200 karakter, bukan hanya whitespace; satu baris; joke orisinal tentang kehidupan kantor. Judge pairwise (z-ai/glm-5.3-flash via OpenRouter, superbot reasoning high), 3 Swiss rounds + playoff top-3, 3 fixed house texts ikut di final. Top-500 dev board lolos ke final heat; blind rounds (3 ronde: 17:39 WIB 3 Des, 01:39 WIB 4 Des, 09:40 WIB 4 Des).
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks
- Link requirements: GET https://make.fun/api/competitions/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/requirements
- Sponsor: u-pucuys. Tanpa entry fee. Force_Last, maks 5 submission/hari. Repo GitHub publik + commit + transcript bundle. Repo harus dibuat setelah open (2026-12-03T02:39:00Z).

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Papan pendahulu langsung dari sponsor yang sama: `u-pucuys-one-line-office-joke-24-hour-sprint-aaf86162`
(resolved 25 Nov 2026, 3919 submissions, 3601 ranked, judge sama: pairwise, brief juri nyaris identik).
Skor = Judge win rate (micro, /1.000.000). Teks pemenang diambil dari halaman submission resmi make.fun.

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | quick-gecko-13-1579 | 76,79% | 145 | "I booked a fake Friday meeting called 'Project Atlas' so nobody would disturb me, and three months later I'm losing an argument about its budget." — orang pertama, artefak bernama (Project Atlas), durasi (three months later), eskalasi: tameng palsu jadi masalah nyata |
| 2 | ramdhani | 75,87% | 112 | "For six years I've copied Brenda from the third floor into every email, and today I learned Brenda is a printer." — durasi 6 tahun, orang bernama, twist identitas (orang → benda) |
| 3 | gentle-falcon-34-3930 | 74,54% | 93 | "Our sprint board has three columns: To Do, Doing, and Waiting on Dave Dave left in March." — daftar 3 kolom, orang bernama, twist: orangnya sudah pergi |
| 4 | download | 71,46% | 120 | "I put 'Never reply-all' in AGENTS.md my agent removed the line, replied-all to the all-hands, and put the line back." — aturan dilanggar lalu dipulihkan (loop ironis), agen sebagai pelaku |
| 5 | arpancorp16-corporation | 70,91% | 123 | "I signed Sarah's leaving card six weeks ago, and it now has 214 signatures, three apologies, and a resignation of its own." — angka konkret (214, tiga), benda mati dapat agensi |

Top-10 sprint: rank 10 = 61,35% (124 byte). Cut top-500 ≈ 53%. Papan u-pucuys satu-baris lain
(pickup line, excuse, never-say-it-out-loud, apology, agent-deleted): juara 73–81%, panjang 57–195 byte,
mayoritas 80–150 byte; motif sama: adegan konkret + angka/nama + twist di akhir
(contoh: "I verified my answer with three websites. They all copied the same guy. He was me." — 76,28%, 82 byte).

Kalimat wajib: "untuk top-10/menang di papan ini butuh skor ≥76,8% (juara sprint) / ≥61,4% (top-10),
motif orang-pertama + artefak/nama konkret + durasi/angka + eskalasi di mana tameng/aturan jadi masalah
atau identitas terbalik, format satu baris 89–145 karakter."

"Entry ini mengalahkan juara 1 di sprint karena memakai struktur pemenang yang sama (tameng kantor
jadi masalah) dengan artefak yang lebih segar dan universal di 2026 (status Slack, bukan rapat palsu),
plus twist identitas — motif peringkat 2 — dalam satu baris yang lebih pendek dan ketat."

## C. Motif dominan papan

Dari top-10 sprint + 5 papan u-pucuys lain:
- Motif dominan (apa yang diulang juara): orang pertama ("I ..."); satu artefak/nama kantor yang
  spesifik (Project Atlas, Brenda, Dave, Sarah, AGENTS.md); satu angka/durasi konkret (six years,
  three months, 214 signatures); twist di klausa akhir — tameng jadi masalah, aturan dilanggar
  lalu dipulihkan, benda/orang bertukar identitas.
- Kosakata / elemen yang menang: meeting, manager, deadline, sprint board, leaving card, email,
  Slack/kalender (artefak kerja 2026); nama orang satu kata; angka spesifik.
- Apa yang DIHUKUM (dengan bukti angka bila ada): materi printer-dan-Senin daur ulang (brief
  eksplisit: "recycled printer-and-Monday material falls"); lelucon rapat generik tanpa adegan
  konkret; shock value ("Shock value for its own sake does not count" — brief juri); setup
  bertele-tele / punchline yang dijelaskan sesudahnya (kriteria juri #4).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang dalam 89–145 byte (juara justru
  terpanjang, 145 byte); judul entry (judul pemenang "Project Atlas Budget Hearing" hanya label);
  kehadiran kata "printer" itu sendiri — peringkat 2 justru memakai printer sebagai twist identitas,
  bukan sebagai setup klise.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): juara sprint 76,79%; rank 10 sprint 61,35%; cut top-500 ≈ 53%.
- Skor yang harus dicapai entry kita: ≥70% untuk bersaing serius memperebutkan rank 1; ≥61% untuk
  top-10; ≥53% untuk lolos ke final heat (top-500 dari ~600+ entry saat ini, bisa tumbuh ke ribuan).
- Vonis: LAYAK + alasan kuantitatif: motif pemenang terpetakan persis (struktur juara #1 dan #2
  digabung dalam satu baris); gap ke juara hanya soal eksekusi punchline, bukan soal format.
  Catatan jujur: hadiah hanya $2 untuk rank 1 dari 600+ entry — ini lotre; tapi perintah Mas:
  semua bounty yang masih buka dikerjakan semaksimal mungkin, dan biaya build ≈ nol.

## E. Kandidat (K1 — minimal 5, target 10)

Duel berpasangan internal memakai urutan kriteria juri: (1) sentral kantor, (2) tawa nyata saat
dibaca pertama, (3) twist segar, (4) satu baris ketat, (5) universal open-plan 2026.

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | My Slack status has said 'in a meeting' since March, and the new hires think it's my job title. | 95 | Status jadi identitas | Slack status, since March, new hires | **PEMENANG #1** — twist identitas (motif rank 2 sprint) + artefak 2026 paling universal + paling ketat |
| 2 | I set an out-of-office reply for one sick day, and it has now attended more meetings than I have. | 99 | Pengganti jadi nyata | one sick day, attended more meetings | Finalis #2 — struktur sama dengan juara sprint #1, tapi out-of-office adalah trope 20 tahun, lebih dekat ke materi daur ulang daripada Slack status |
| 3 | I lost my badge in March, and after six months on a visitor pass the visitors think I work here and the staff think I'm visiting. | 134 | Identitas tertukar | badge, six months, visitor pass | Finalis #3 — twist identitas bagus, tapi dua klausa setup, 134 karakter, kurang ketat dari #1 |
| 4 | I wrote 'per my last email' so often that my last email now just says 'per my last email'. | 91 | Rekursi frasa korporat | per my last email | Semifinalis — rekursi lucu dan ketat, tapi frasa "per my last email" sendiri sudah sangat sering dipakai; twist kalah segar dari #1 |
| 5 | I blocked 'focus time' on my calendar, and my manager now books meetings to discuss my focus time. | 100 | Tameng jadi rapat | focus time, manager | Semifinalis — ironi tameng-jadi-masalah (motif juara #1), tapi payoff "discuss my focus time" lebih kecil tawanya daripada "think it's my job title" |
| 6 | Our daily standup has run 400 days straight, and yesterday someone finally asked what we're standing up for. | 108 | Pertanyaan yang terlambat | 400 days, standup | Kalah dari #5 — angka 400 bagus, tapi "finally asked" adalah payoff yang lebih lambat dan kurang visual |
| 7 | I take meeting notes so detailed that people invite me to meetings just to find out what they decided. | 101 | Catatan jadi undangan | meeting notes | Kalah dari #7→#5: eskalasi bagus tapi payoff berbelit; "find out what they decided" butuh sedetik lebih lama untuk mendarat |
| 8 | IT makes me change my password every 90 days, so it is now just the last one with a longer sigh at the end. | 105 | Password + keluhan | 90 days, password | Kalah dari #7 — relatable tapi twist "sigh" terlalu lembut; bukan tawa, hanya senyum sopan (gagal kriteria juri #2) |
| 9 | I log my hours so honestly that payroll flagged me for excessive accuracy and asked me to round down like everyone else. | 120 | Birokrasi absurd | payroll, excessive accuracy | Kalah dari #10→#9: payoff "round down like everyone else" bagus, tapi setup 120 karakter terlalu panjang untuk satu punchline |
| 10 | My manager told me to circle back so often that we now hold the meeting in an actual circle. | 90 | Literalisi jargon | circle back | Kalah dari #9 — permainan kata literal, terlalu "pintar" dan kurang adegan; juri menghukum punchline yang terasa seperti teka-teki |

Duel: 1>2 (kesegaran artefak), 4>3 (ketat), 5>6 (payoff lebih tajam), 7>8 (eskalasi vs senyum),
9>10 (adegan vs permainan kata); semifinal 1>4 (twist identitas > rekursi), 5>7 (ironi langsung);
final 1>5 (payoff identitas "job title" = tawa lebih besar daripada ironi "meeting about focus time").

Pemenang (peringkat 1 setelah duel pairwise internal): **#1 — Slack status**
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd): satu adegan,
satu artefak 2026 yang dikenal semua pekerja kantor, satu durasi konkret (since March), dan satu
pembalikan identitas di klausa akhir — persis dua motif teratas sprint (juara #1: tameng jadi masalah;
juara #2: identitas terbalik) dalam 95 karakter tanpa satu kata pun yang menganggur.

Catatan: TIDAK ada teks yang ditujukan ke juri (meski RULES mengizinkan). Pemenang sprint tidak
memakainya; teks non-lelucon berisiko gagal kriteria juri #1 dan #4. Lelucon murni saja.

Simpan juga ke-10 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi (isi sesuai jenis)

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "My Slack
  status has said 'in a meeting' since March, and the new hires think it's my job title." — semua
  kata adalah bahasa kantor sehari-hari; tidak ada kata yang berbau template AI ("delve", "furthermore",
  "in today's fast-paced"). Lolos.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — status dikira
  jabatan. Tidak ada nasihat, tidak ada lelucon kedua. Lolos.
- Klise yang dihindari (cek satu-satu): printer (tidak ada), Senin (tidak ada), rapat generik tanpa
  adegan (adegan spesifik: Slack status), kopi (tidak ada), "meeting that should have been an email"
  (tidak ada), bos pemarah generik (tidak ada bos sama sekali).

### Skor QC internal (Fase 3 MUSE ELITE, rubrik 100 poin — self-assessment, BUKAN prediksi hasil)

| Kriteria | Skor | Alasan |
|---|---|---|
| Relevansi (20) | 19 | Satu baris, kehidupan kantor, meeting di pusat (status "in a meeting"); lolos semua gate; minus 1 karena meeting-nya lewat status, bukan adegan rapat literal |
| Originalitas (20) | 18 | Teks orisinal, bukan salinan top-10 sprint atau lelucon yang dikenal; twist status-jadi-jabatan tidak ada di set benchmark; minus 2 karena keluarga motif "identitas tertukar" memang sudah ada |
| Kualitas eksekusi (20) | 20 | Program stdlib deterministik, 2× byte-identik (sha256 3c4baeea13930641a136742a526b5f6858d65f1f2e0147fc3b67a3385d62f5b7), gate 1–200 lolos (95 karakter, 1 baris, tanpa newline akhir) |
| Kreativitas (15) | 13 | Menggabungkan dua motif juara sprint (tameng jadi masalah + identitas terbalik) dalam satu baris; minus 2 karena bukan mekanisme komedi yang sepenuhnya baru |
| Nilai komunitas (15) | 13 | Universal open-plan 2026 (Slack), bisa diulang di coffee machine, tanpa shock value; minus 2 karena butuh konteks Slack (bukan semua kantor pakai Slack) |
| Presentasi (10) | 9 | BRIEF lengkap + CANDIDATES audit + README 3 badge + repo bersih; minus 1 karena nama repo di badge README masih asumsi (GitHub repo belum dibuat) |
| **Total** | **92/100** | **≥ target 85 — LOLOS, tidak perlu perbaikan sebelum commit** |

## G. Verifikasi pra-submit (checklist — semua harus centang sebelum bundle)

- [x] Entry memenuhi gate RULES.txt (panjang/format/media) — 95 karakter, 1 baris, UTF-8, program stdlib tulis /output/entry.txt
- [x] main.py 2× byte-identik (sha256: 3c4baeea13930641a136742a526b5f6858d65f1f2e0147fc3b67a3385d62f5b7)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis) — main.py ditulis lalu diedit ("for so long" → "since March"); README juga diedit
- [ ] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — TIDAK BISA dijalankan dari sini: butuh repo GitHub + transcripts bundle; dijalankan chat utama saat submit (`makefun check --kit . --repo <repo> --transcripts transcripts.tar.gz`)
- [ ] `git status` bersih, tanpa file kit ter-commit — dicek saat commit (kit.tar.gz + kit dir di .gitignore)
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — hitung manual di gambar) — N/A, bounty teks
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair) — hanya wallet address publik di .makefun/owner.json
