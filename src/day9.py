# -*- coding: utf-8 -*-
from lib_days import *
V=[('経済','けいざい','ekonomi',0),('銀行','ぎんこう','bank',0),('輸出','ゆしゅつ','ekspor',0),('輸入','ゆにゅう','impor',0),('景気','けいき','kondisi ekonomi',0),
('需要','じゅよう','permintaan',1),('供給','きょうきゅう','pasokan',1),('価格','かかく','harga',1),('物価','ぶっか','harga barang-barang',1),('収入','しゅうにゅう','pendapatan',1),
('支出','ししゅつ','pengeluaran',1),('利益','りえき','laba, keuntungan',1),('赤字','あかじ','defisit, rugi',1),('黒字','くろじ','surplus, untung',1),('取引','とりひき','transaksi',1),
('販売','はんばい','penjualan',1),('競争','きょうそう','persaingan',1),('市場','しじょう','pasar',1),('投資','とうし','investasi',1),('経営','けいえい','pengelolaan usaha',1),
('企業','きぎょう','perusahaan',1),('労働','ろうどう','kerja, tenaga kerja',1),('雇う','やとう','mempekerjakan',1),('負担','ふたん','beban',1),('営業','えいぎょう','sales, usaha dagang',1)]
BQ=[
B(41,'Bunpou · N3','去年（　）、今年は雪が少ない。','に比べて',['によって','にとって','について'],'～に比べて = dibandingkan. Dibanding tahun lalu, salju tahun ini sedikit.'),
B(42,'Bunpou · N3','都会（　）、田舎は物価が安い。','に比べて',['につれて','をめぐって','に基づいて'],'都会に比べて = dibandingkan kota besar, desa harganya murah.'),
B(43,'Bunpou · N2','雨がひどいので、試合を中止せ（　）。','ざるを得ない',['ずにすむ','ようがない','かねない'],'する → せざるを得ない = terpaksa harus (membatalkan).'),
B(44,'Bunpou · N2','上司の命令だから、行か（　）。','ざるを得ない',['てはいられない','ようがない','ないではおかない'],'行かざるを得ない = terpaksa harus pergi (Vない + ざるを得ない).'),
B(45,'Bunpou · N2','明日は大事な試験だから、遊んでいる（　）。','わけにはいかない',['わけがない','ことはない','はずがない'],'～わけにはいかない = tidak bisa (karena keadaan/kewajiban). Tidak bisa bermain-main.'),
B(46,'Bunpou · N2','約束したのだから、今さら断る（　）。','わけにはいかない',['ことはない','にすぎない','だけのことはある'],'断るわけにはいかない = tidak bisa menolak karena sudah berjanji.'),
B(47,'Bunpou · N2','ニュース（　）、来月から物価が上がるそうだ。','によると',['をめぐって','に比べて','に対して'],'～によると～そうだ = menurut ... katanya (sumber informasi).')]
P1='私の兄は銀行で働いている。毎日、お金のことで忙しいが、休みの日は家族と過ごすのを楽しみにしている。最近は景気がよくなったので、仕事が少し増えたそうだ。'
P2='A社は、新しい商品の販売を始めたが、価格が高すぎて売れなかった。そこで、品質を保ちながらコストを削減し、価格を下げた。すると、需要が急に増え、会社は黒字になった。'
DQ=[
Dk(51,'Dokkai · N3',P1,'兄はどこで働いていますか。','銀行',['学校','病院','駅'],'本文: 私の兄は銀行で働いている。'),
Dk(52,'Dokkai · N3',P1,'最近、兄の仕事はどうなりましたか。','景気がよくなって、少し増えた',['景気が悪くなって、減った','休みが増えて、楽になった','家族のために、やめた'],'本文: 景気がよくなったので、仕事が少し増えた。'),
Dk(53,'Dokkai · N2',P2,'A社の商品が最初に売れなかった理由は何ですか。','価格が高すぎたから',['品質が悪かったから','販売を始めなかったから','需要がなかったから'],'本文: 価格が高すぎて売れなかった。'),
Dk(54,'Dokkai · N2',P2,'会社が黒字になったのはなぜですか。','価格を下げて、需要が増えたから',['品質を下げたから','社員を増やしたから','商品を値上げしたから'],'価格を下げた → 需要が急に増えた → 黒字になった。')]
D=dict(DAY=9,THEME='経済とビジネス (ekonomi & bisnis)',TAG='N3 + N2 (fokus N2)',V=V,NSTART=5,VOCAB_HEADER='N3 ×5 + N2 ×20 · abu-abu ※ = N2',
BUNPOU=[
dict(n='～に比べて',lv='N3',form='N + に比べて',arti='dibandingkan dengan.',ex='去年{きょねん}に比{くら}べて、今年{ことし}は物価{ぶっか}が上{あ}がった。',id='Dibandingkan tahun lalu, harga naik tahun ini.'),
dict(n='～ざるを得ない',lv='N2',form='Vない(ない除く) + ざるを得ない',arti='terpaksa harus (する→せざる).',ex='赤字{あかじ}が続{つづ}くなら、店{みせ}を閉{し}めざるを得{え}ない。',id='Kalau rugi terus, terpaksa menutup toko.'),
dict(n='～わけにはいかない',lv='N2',form='Vる + わけにはいかない',arti='tidak bisa (karena alasan/kewajiban).',ex='大切{たいせつ}な取引先{とりひきさき}の頼{たの}みだから、断{ことわ}るわけにはいかない。',id='Karena permintaan klien penting, tak bisa menolak.')],
PRACTICE_A=['先月{せんげつ}に比{くら}べて、収入{しゅうにゅう}が減{へ}った。','会社{かいしゃ}が赤字{あかじ}で、人{ひと}を減{へ}らさざるを得{え}ない。'],
PRACTICE_B=['Dibandingkan tahun lalu, harga naik.','Karena sakit, saya terpaksa tidak masuk kerja.'],
STORY='[w:経済]の[w:市場]では、[w:需要]と[w:供給]で[w:価格]が決まる。[w:景気]が悪く、去年[g:に比べて][w:物価]が上がったのに[w:収入]は増えず、家庭は[w:支出]を減らさ[g:ざるを得ない]。ある[w:企業]は[w:輸出]が好調で[w:黒字]になったが、[w:輸入]に頼る会社は[w:赤字]だった。社長は[w:競争]に勝つため、[w:営業]を強め、[w:販売]を[w:投資]で伸ばそうとした。しかし、[w:銀行]からの借金は[w:負担]が大きい。[w:経営]が苦しくても、[w:労働]者を[w:雇う]責任があるので、やめる[g:わけにはいかない]。[w:取引]先の信頼を守り、[w:利益]を出したい。',
STORY_ID='Di pasar, harga ditentukan oleh permintaan dan pasokan. Saat ekonomi lesu, harga barang naik dibanding tahun lalu tetapi pendapatan tetap, jadi keluarga terpaksa menekan pengeluaran. Sebuah perusahaan surplus berkat ekspor, sedangkan yang bergantung impor merugi. Sang direktur memperkuat sales dan menambah penjualan lewat investasi demi memenangi persaingan, tetapi utang bank menjadi beban. Sesulit apa pun manajemennya, ia punya tanggung jawab mempekerjakan karyawan, jadi tak bisa berhenti. Ia ingin menjaga kepercayaan mitra transaksi dan meraih laba.',
READ=[2,3,5,9,10,14,17,24],MEAN=[6,11,12,16,23],WRITE=[(7,['値格','価略','債格']),(18,['役資','投貸','授資']),(19,['軽営','経栄','経宮'])],BQ=BQ,DQ=DQ)
