# -*- coding: utf-8 -*-
from lib_days import *
V=[('環境','かんきょう','lingkungan',0),('技術','ぎじゅつ','teknologi, teknik',0),('機械','きかい','mesin',0),('自然','しぜん','alam',0),('発明','はつめい','penemuan',0),
('資源','しげん','sumber daya',1),('汚染','おせん','pencemaran',1),('温暖化','おんだんか','pemanasan (global)',1),('開発','かいはつ','pengembangan',1),('普及','ふきゅう','penyebaran, meluas',1),
('効率','こうりつ','efisiensi',1),('装置','そうち','alat, perangkat',1),('製品','せいひん','produk',1),('製造','せいぞう','pembuatan, produksi',1),('活用','かつよう','pemanfaatan',1),
('保存','ほぞん','penyimpanan',1),('循環','じゅんかん','sirkulasi, daur',1),('削減','さくげん','pengurangan',1),('発生','はっせい','terjadi, timbul',1),('回復','かいふく','pemulihan',1),
('豊富','ほうふ','melimpah',1),('限界','げんかい','batas',1),('実現','じつげん','perwujudan',1),('消費','しょうひ','konsumsi',1),('生産','せいさん','produksi',1)]
BQ=[
B(21,'Bunpou · N3','電車が遅れた（　）、会議に間に合わなかった。','せいで',['おかげで','ように','ところで'],'～せいで = gara-gara (akibat buruk). Terlambat rapat karena kereta telat.'),
B(22,'Bunpou · N3','寝不足の（　）、頭が痛い。','せいで',['おかげで','ばかりで','ものの'],'寝不足のせいで = gara-gara kurang tidur (hasil buruk).'),
B(23,'Bunpou · N2','この町は少しずつ変わり（　）。','つつある',['ようがない','かねる','っぱなしだ'],'Vます語幹 + つつある = sedang berangsur berubah.'),
B(24,'Bunpou · N2','景気は回復し（　）。','つつある',['ようがない','かねない','きれない'],'回復しつつある = ekonomi sedang berangsur pulih.'),
B(25,'Bunpou · N2','人口の減少（　）、学校の数も減っている。','に伴って',['に対して','をめぐって','によると'],'～に伴って = seiring dengan. Penduduk turun, jumlah sekolah ikut turun.'),
B(26,'Bunpou · N2','円安（　）、輸入品の値段が上がった。','に伴って',['に基づいて','にもかかわらず','に対して'],'円安に伴って = seiring yen melemah, harga barang impor naik.'),
B(27,'Bunpou · N2','雨（　）、多くの人が集まった。','にもかかわらず',['のせいで','に伴って','つつある'],'～にもかかわらず = meskipun. Meskipun hujan, banyak orang berkumpul.')]
P1='私の家では、ごみを分けて捨てている。紙、プラスチック、びんなど、種類が多くて面倒だが、リサイクルすれば資源を守ることができる。最近は、買い物に自分のバッグを持っていく人も増えた。'
P2='電気自動車の普及に伴って、排出ガスは減りつつある。しかし、電気を作る発電所で化石燃料を使えば、環境への負担は変わらない。本当の改善のためには、車だけでなく、エネルギーの作り方も見直す必要がある。'
DQ=[
Dk(31,'Dokkai · N3',P1,'筆者の家ではごみをどうしていますか。','種類ごとに分けて捨てている',['全部同じ袋に入れている','毎日燃やしている','店に持っていっている'],'本文: ごみを分けて捨てている。'),
Dk(32,'Dokkai · N3',P1,'最近増えたのはどんな人ですか。','自分のバッグを持って買い物に行く人',['ごみを分けない人','リサイクルを面倒だと言う人','買い物をしない人'],'本文: 買い物に自分のバッグを持っていく人も増えた。'),
Dk(33,'Dokkai · N2',P2,'筆者の主張は何ですか。','車だけでなく、エネルギーの作り方も見直すべきだ',['電気自動車は環境に悪い','発電所をもっと増やすべきだ','排出ガスはまったく減っていない'],'本当の改善には、エネルギーの作り方も見直す必要がある。'),
Dk(34,'Dokkai · N2',P2,'「排出ガスは減りつつある」の意味は何ですか。','少しずつ減っている',['もう全部なくなった','増え続けている','減る予定はない'],'～つつある = sedang berangsur (berubah): berangsur berkurang.')]
D=dict(DAY=8,THEME='環境と技術 (lingkungan & teknologi)',TAG='N3 + N2 (fokus N2)',V=V,NSTART=5,VOCAB_HEADER='N3 ×5 + N2 ×20 · abu-abu ※ = N2',
BUNPOU=[
dict(n='～せいで',lv='N3',form='N / 普通形 + せいで',arti='gara-gara (penyebab hal buruk).',ex='雨{あめ}のせいで、試合{しあい}が中止{ちゅうし}になった。',id='Gara-gara hujan, pertandingan dibatalkan.'),
dict(n='～つつある',lv='N2',form='Vます形(語幹) + つつある',arti='sedang berangsur (berubah).',ex='地球{ちきゅう}の気温{きおん}は少{すこ}しずつ上{あ}がりつつある。',id='Suhu bumi sedang berangsur naik.'),
dict(n='～に伴って',lv='N2',form='N / Vる + に伴って',arti='seiring dengan (perubahan).',ex='技術{ぎじゅつ}の進歩{しんぽ}に伴{ともな}って、生活{せいかつ}は便利{べんり}になった。',id='Seiring kemajuan teknologi, hidup jadi praktis.')],
PRACTICE_A=['地球{ちきゅう}は温暖化{おんだんか}しつつある。','工場{こうじょう}のせいで、川{かわ}が汚{よご}れた。'],
PRACTICE_B=['Seiring berkembangnya teknologi, produk menyebar.','Gara-gara mesin rusak, produksi berhenti.'],
STORY='[w:自然]の[w:資源]は[w:豊富]に見えるが、[w:消費]が増え、[w:限界]に近づき[g:つつある]。工場の[w:生産]や[w:製造][g:のせいで][w:汚染]が[w:発生]し、[w:環境]が悪くなった。[w:温暖化]も進んでいる。しかし新しい[w:技術]の[w:開発][g:に伴って]、希望も見えてきた。[w:効率]のよい[w:機械]や[w:装置]が[w:普及]し、[w:製品]の[w:保存]と[w:循環]が[w:実現]しつつある。これは大きな[w:発明]だ。ごみの[w:削減]や資源の[w:活用]で、[w:回復]する日は来るだろう。',
STORY_ID='Sumber daya alam tampak melimpah, tetapi konsumsi bertambah dan batasnya kian dekat. Akibat produksi dan pembuatan di pabrik, pencemaran timbul dan lingkungan memburuk. Pemanasan global juga berlanjut. Namun seiring pengembangan teknologi baru, harapan mulai terlihat. Mesin dan perangkat yang efisien menyebar, dan penyimpanan serta daur ulang produk mulai terwujud. Ini penemuan besar. Dengan mengurangi sampah dan memanfaatkan sumber daya, hari pemulihan akan tiba.',
READ=[5,6,7,9,14,17,18,22],MEAN=[10,15,16,20,21],WRITE=[(8,['問発','開登','関発']),(19,['回腹','同復','回後']),(24,['生座','性産','生彦'])],BQ=BQ,DQ=DQ)
