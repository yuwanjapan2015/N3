# Prompt reset (tempel ke Claude setelah sesi/container ter-reset)

Lanjutkan proyek lembar belajar JLPT harian saya. Balas dalam bahasa Indonesia.

## Konteks
Saya belajar JLPT, target lulus N2 tahun depan. Setiap hari ada 1 lembar A4 (PDF) + 2 halaman kuis web. Hari 1-10 sudah jadi.
Repo GitHub saya: yuwanjapan2015/N3 (public, GitHub Pages aktif). URL dasar: https://yuwanjapan2015.github.io/N3
Hanya sentuh repo itu. Mulai dengan add_repo (owner yuwanjapan2015, repo N3, access push), clone ke /home/claude/n3, lalu BACA folder src/ (generator, template, data day7-day10, PROMPT.md ini). Jangan tulis ulang dari nol kalau src/ ada.

## Format lembar A4 (794x1123 px, 1 halaman, saya cetak A4 100%)
1. 文法 Bunpou: 3 pola. Tiap pola: rumus, arti singkat (Indonesia), contoh kalimat dengan furigana, terjemahan.
2. 言葉 Kotoba: tabel 25 kata, kolom Kanji / Furigana / Arti (tanpa kolom kanji terpisah). Kata N2 ditandai ※ dan baris abu-abu. Kata kana saja: furigana "–".
3. 練習 Latihan (tulis tangan): A = 2 kalimat Jepang -> tulis arti Indonesia (2 garis); B = 2 kalimat Indonesia -> tulis Jepang (2 garis); C = 2 garis kalimat sendiri.
4. 短い話 Cerita: cerita pendek TANPA furigana, memakai SEMUA 25 kata + 3 pola. Kata = latar biru muda, pola = garis bawah. Lalu terjemahan Indonesia (maks ~520 karakter).
Bawah: dua kotak putus-putus "Link 1 · Kuis 27 soal" dan "Link 2 · Hafalan 25 kata", masing-masing teks URL + QR.

## Komposisi isi
- Hari 1-5: N3 saja. Hari 6: separuh N3 separuh N2. Hari 7 dan seterusnya (fokus N2): bunpou 2 N2 + 1 N3; kotoba 20 N2 + 5 N3; cerita dan soal condong N2.
- Hari 11 dst: lanjutkan pola Hari 7-10 kecuali saya ubah. Tema baru tiap hari, jangan ulangi pola/kata lama.
- Sudah dipakai. Bunpou: ようにする, ことにする, たばかり, ようになる, ことになる, はずだ, ようだ, ところだ, ために, そうだ, らしい, はずがない, ことがある, ば〜ほど, によると, ておく, ことはない, にもかかわらず, に対して, に基づいて, をめぐって, せいで, つつある, に伴って, に比べて, ざるを得ない, わけにはいかない, くせに, からといって, ばかりか.
- Tema: 1 新生活, 2 職場, 3 買い物とお金, 4 健康と病院, 5 旅行と交通, 6 学校と勉強, 7 社会とニュース, 8 環境と技術, 9 経済とビジネス, 10 人間関係と気持ち. Daftar kata tiap hari ada di src/day*.py (Hari 1-6 cek k*.html/h*.html di repo).
- Usul tema Hari 11+: 医療と福祉, 教育と文化, 仕事と働き方, 法律と権利, 災害と安全.

## Kuis (halaman web mandiri, tanpa login, k{D}.html dan h{D}.html di root repo)
- Kuis 27 soal: 8 bacaan kanji, 5 arti kata, 3 menulis kanji, 7 bunpou (2 N3 + 5 N2), 4 dokkai (2 bacaan x 2 soal; satu N3, satu N2).
- Hafalan 25 soal: 1 soal per kata, bergantian kanji->arti dan arti->kanji.
- Urutan soal DIACAK tiap halaman dibuka dan tiap tombol Ulangi.
- Tombol Finish aktif hanya setelah semua soal terjawab. Setelah Finish: skor + daftar soal salah dengan jawaban benar dan penjelasan. Ada tombol Ulangi. Mode terang/gelap, nyaman di HP.
- Update index.html (daftar Hari 1..N) lewat src/make_index.py.

## Cara kerja (pakai src/)
1. Tulis src/day{D}.py (ikuti day7.py: V, BUNPOU, PRACTICE_A/B, STORY dengan [w:kata] dan [g:pola], STORY_ID, READ/MEAN/WRITE, BQ, DQ).
2. python3 src/build_all.py D  -> PDF + k/h + QR di folder scratchpad/out.
3. Cek: PDF 1 halaman, tidak ada teks terpotong (render pdftoppm lalu lihat), QR terbaca (cv2) ke URL GitHub Pages yang benar, tes Playwright: urutan soal beda tiap load, Finish dan Ulangi jalan, tanpa error JS.
4. Salin k{D}.html, h{D}.html ke root repo, jalankan make_index.py, commit, push ke main. Simpan juga src/day{D}.py.
5. Kirim PDF ke saya. Arti kata maksimal ~20 karakter (baris tidak boleh membungkus).
