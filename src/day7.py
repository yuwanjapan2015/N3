# -*- coding: utf-8 -*-
from lib_days import *
V=[('事件','じけん','kejadian, kasus',0),('事故','じこ','kecelakaan',0),('政治','せいじ','politik',0),('社会','しゃかい','masyarakat',0),('法律','ほうりつ','hukum, undang-undang',0),
('報道','ほうどう','pemberitaan',1),('統計','とうけい','statistik',1),('傾向','けいこう','kecenderungan',1),('現状','げんじょう','kondisi saat ini',1),('実態','じったい','keadaan sebenarnya',1),
('深刻','しんこく','serius, parah',1),('批判','ひはん','kritik',1),('主張','しゅちょう','pendapat, klaim',1),('議論','ぎろん','diskusi, debat',1),('実施','じっし','pelaksanaan',1),
('対策','たいさく','langkah antisipasi',1),('維持','いじ','mempertahankan',1),('改善','かいぜん','perbaikan',1),('拡大','かくだい','perluasan',1),('減少','げんしょう','penurunan',1),
('増加','ぞうか','peningkatan',1),('公共','こうきょう','umum, publik',1),('制度','せいど','sistem, aturan',1),('方針','ほうしん','kebijakan, arah',1),('被害','ひがい','kerugian, korban',1)]
BQ=[
B(1,'Bunpou · N3','親の意見（　）、子どもははっきり反対した。','に対して',['にとって','によって','について'],'意見に対して反対する = menentang terhadap pendapat. にとって (bagi), によって (oleh/tergantung), について (tentang) tidak cocok.'),
B(2,'Bunpou · N3','姉は社交的な（　）、妹は内気だ。','のに対して',['ために','ばかりか','によると'],'「AのにたいしてB」menyatakan kontras: kakak ramah, adiknya pemalu.'),
B(3,'Bunpou · N2','この映画は実際にあった事件（　）作られた。','に基づいて',['に対して','をめぐって','に伴って'],'～に基づいて = berdasarkan. Film dibuat berdasarkan kejadian nyata.'),
B(4,'Bunpou · N2','統計（　）、来年の売り上げを予測した。','に基づいて',['をめぐって','に対して','に比べて'],'統計に基づいて予測する = memprediksi berdasarkan statistik.'),
B(5,'Bunpou · N2','遺産（　）、兄弟が争っている。','をめぐって',['に基づいて','に対して','によって'],'～をめぐって = seputar (isu yang diperebutkan/diperdebatkan): kakak-adik berebut warisan.'),
B(6,'Bunpou · N2','新しい制度（　）、賛成と反対の意見が対立している。','をめぐって',['に基づいて','にかけて','につれて'],'制度をめぐって意見が対立 = pendapat berbenturan seputar sistem baru.'),
B(7,'Bunpou · N2','彼の発言（　）、批判が相次いだ。','に対して',['によって','にとって','につれて'],'発言に対して批判 = kritik terhadap ucapannya.')]
DQ=[
Dk(11,'Dokkai · N3','最近、駅のホームで事故が増えている。原因は、歩きながらスマホを見る人が多いことだ。駅では「立ち止まって使ってください」と放送しているが、守らない人もいる。','事故が増えている原因は何ですか。','スマホを見ながら歩く人が多いこと',['駅の放送が大きすぎること','ホームが狭くなったこと','電車がよく遅れること'],'本文: 原因は、歩きながらスマホを見る人が多いこと。'),
Dk(12,'Dokkai · N3','最近、駅のホームで事故が増えている。原因は、歩きながらスマホを見る人が多いことだ。駅では「立ち止まって使ってください」と放送しているが、守らない人もいる。','駅は何をしていますか。','放送で注意している',['ホームを広くしている','スマホを禁止している','電車を増やしている'],'本文: 「立ち止まって使ってください」と放送している。'),
Dk(13,'Dokkai · N2','ある調査によると、若者の新聞離れが進んでいる。一方で、ニュースをスマホで読む人は増加している。しかし、ネットのニュースは短い見出しだけで判断されやすく、内容が正しく理解されないという批判もある。','この文章の内容に合うものはどれですか。','ネットのニュースは増えたが、理解の仕方に問題があるという意見もある',['新聞を読む若者が増えている','ネットのニュースは長くて読まれない','スマホでニュースを読む人は減っている'],'新聞離れ、スマホでニュースを読む人は増加、でも見出しだけで判断される批判がある。'),
Dk(14,'Dokkai · N2','ある調査によると、若者の新聞離れが進んでいる。一方で、ニュースをスマホで読む人は増加している。しかし、ネットのニュースは短い見出しだけで判断されやすく、内容が正しく理解されないという批判もある。','「批判」の内容は何ですか。','見出しだけで判断されやすいこと',['新聞が高すぎること','スマホの画面が小さいこと','ニュースの数が少ないこと'],'批判の内容 = 短い見出しだけで判断されやすく、内容が正しく理解されない。')]
D=dict(DAY=7,THEME='社会とニュース (masyarakat & berita)',TAG='N3 + N2 (fokus N2)',V=V,NSTART=5,VOCAB_HEADER='N3 ×5 + N2 ×20 · abu-abu ※ = N2',
BUNPOU=[
dict(n='～に対して',lv='N3',form='N + に対して',arti='terhadap; berbeda dengan (kontras).',ex='客{きゃく}の苦情{くじょう}に対{たい}して、店{みせ}は丁寧{ていねい}に謝{あやま}った。',id='Toko meminta maaf dengan sopan atas keluhan pelanggan.'),
dict(n='～に基づいて',lv='N2',form='N + に基づいて / に基づく',arti='berdasarkan (data, aturan, fakta).',ex='調査{ちょうさ}の結果{けっか}に基{もと}づいて、計画{けいかく}を変更{へんこう}した。',id='Rencana diubah berdasarkan hasil survei.'),
dict(n='～をめぐって',lv='N2',form='N + をめぐって',arti='seputar (isu yang dipersoalkan).',ex='新{あたら}しい法律{ほうりつ}をめぐって、激{はげ}しい議論{ぎろん}があった。',id='Terjadi perdebatan sengit seputar undang-undang baru.')],
PRACTICE_A=['調査{ちょうさ}に基{もと}づいて、対策{たいさく}を考{かんが}えた。','新{あたら}しい制度{せいど}をめぐって、意見{いけん}が分{わ}かれている。'],
PRACTICE_B=['Guru marah terhadap murid yang terlambat.','Berdasarkan statistik, kecelakaan menurun.'],
STORY='ニュースの[w:報道]では、毎日のように[w:事件]や[w:事故]が伝えられる。[w:統計][g:に基づいて]見ると、交通[w:事故]は[w:減少]しているが、ネットの[w:被害]は[w:増加]する[w:傾向]にある。[w:社会]の[w:実態]を知るほど、[w:現状]は[w:深刻]だと思う。[w:政治]家は[w:対策]を[w:実施]すると言うが、新しい[w:制度][g:をめぐって][w:議論]が続き、[w:批判]も多い。ある人は[w:法律]の強化を[w:主張]し、別の人は[w:公共]サービスの[w:維持]が先だと言う。国の[w:方針][g:に対して]不満もあるが、[w:改善]と[w:拡大]を求める声は強い。',
STORY_ID='Dalam pemberitaan, hampir tiap hari kejadian dan kecelakaan diwartakan. Berdasarkan statistik, kecelakaan lalu lintas menurun, tetapi kerugian di internet cenderung meningkat. Makin tahu keadaan nyata masyarakat, makin terasa kondisi saat ini serius. Politisi berjanji melaksanakan langkah antisipasi, tetapi debat seputar sistem baru terus berlanjut dan kritiknya banyak. Ada yang menuntut hukum diperketat, ada yang bilang mempertahankan layanan publik lebih dulu. Ada ketidakpuasan terhadap kebijakan negara, namun suara yang meminta perbaikan dan perluasan kuat.',
READ=[5,6,8,9,12,14,16,22],MEAN=[7,10,11,15,24],WRITE=[(7,['頃向','傾尚','傾白']),(13,['義論','議輪','儀論']),(17,['改普','改喜','攻善'])],BQ=BQ,DQ=DQ)
