# -*- coding: utf-8 -*-
from lib_days import *
V=[('気持ち','きもち','perasaan',0),('態度','たいど','sikap',0),('性格','せいかく','watak, sifat',0),('喧嘩','けんか','pertengkaran',0),('我慢','がまん','menahan diri',0),
('信頼','しんらい','kepercayaan',1),('尊敬','そんけい','menghormati',1),('遠慮','えんりょ','sungkan, segan',1),('配慮','はいりょ','perhatian, empati',1),('親しい','したしい','akrab, dekat',1),
('誤解','ごかい','salah paham',1),('反省','はんせい','introspeksi',1),('後悔','こうかい','penyesalan',1),('納得','なっとく','paham, menerima',1),('同情','どうじょう','simpati, iba',1),
('励ます','はげます','menyemangati',1),('慰める','なぐさめる','menghibur',1),('迷惑','めいわく','gangguan, merepotkan',1),('自慢','じまん','bangga, pamer',1),('嫌がる','いやがる','tidak suka, enggan',1),
('不満','ふまん','ketidakpuasan',1),('不安','ふあん','cemas, khawatir',1),('緊張','きんちょう','tegang, gugup',1),('相手','あいて','lawan, pihak lain',1),('感謝','かんしゃ','terima kasih, syukur',1)]
BQ=[
B(61,'Bunpou · N3','彼は何も知らない（　）、えらそうに話す。','くせに',['おかげで','ために','ところに'],'～くせに = padahal (nada mengkritik). Padahal tidak tahu apa-apa, bicaranya sok.'),
B(62,'Bunpou · N3','子どもの（　）、大人のようなことを言う。','くせに',['せいで','ほどに','ように'],'Nの + くせに = padahal masih anak-anak, bicaranya seperti orang dewasa.'),
B(63,'Bunpou · N2','安い（　）、買いすぎるのはよくない。','からといって',['からこそ','ばかりか','せいで'],'～からといって～のはよくない = meski murah, tidak baik membeli kebanyakan.'),
B(64,'Bunpou · N2','日本に住んでいる（　）、日本語が上手とは限らない。','からといって',['ついでに','おかげで','くせに'],'～からといって～とは限らない = tinggal di Jepang bukan berarti pasti pandai.'),
B(65,'Bunpou · N2','彼は英語（　）、中国語も話せる。','ばかりか',['くせに','からといって','せいで'],'～ばかりか～も = bukan hanya bahasa Inggris, bahkan bahasa Mandarin.'),
B(66,'Bunpou · N2','この薬は効かない（　）、副作用もある。','ばかりか',['からこそ','かわりに','ものの'],'効かないばかりか副作用もある = obat tak manjur, bahkan ada efek samping.'),
B(67,'Bunpou · N2','友だちの秘密だから、人に話す（　）。','わけにはいかない',['ばかりか','くせに','からといって'],'人に話すわけにはいかない = tidak bisa menceritakannya (karena rahasia teman).')]
P1='友だちと喧嘩した次の日、私はどうしても謝れなかった。でも、友だちから「昨日はごめんね」とメッセージが来た。うれしくて、すぐに返事を書いた。'
P2='親しい人に対して、つい遠慮のない言い方をしてしまうことがある。しかし、親しいからといって、相手の気持ちを考えなくていいわけではない。むしろ、親しい相手だからこそ、感謝や配慮を言葉にして伝えることが大切だ。'
DQ=[
Dk(71,'Dokkai · N3',P1,'喧嘩の次の日、筆者はどうしましたか。','どうしても謝れなかった',['すぐに謝った','友だちに会わなかった','メッセージを書いた'],'本文: どうしても謝れなかった。'),
Dk(72,'Dokkai · N3',P1,'メッセージを読んで、筆者はどう思いましたか。','うれしかった',['悲しかった','腹が立った','不安になった'],'本文: うれしくて、すぐに返事を書いた。'),
Dk(73,'Dokkai · N2',P2,'筆者が言いたいことは何ですか。','親しい相手にも、感謝や配慮を言葉で伝えるべきだ',['親しい人には遠慮しなくていい','相手の気持ちは考えなくていい','感謝は心の中だけでいい'],'親しい相手だからこそ、感謝や配慮を言葉にして伝えることが大切。'),
Dk(74,'Dokkai · N2',P2,'「遠慮のない言い方」とはどんな言い方ですか。','相手に気を使わない言い方',['とても丁寧な言い方','小さい声での言い方','短くて分かりやすい言い方'],'遠慮のない = tanpa sungkan, tidak menjaga perasaan lawan bicara.')]
D=dict(DAY=10,THEME='人間関係と気持ち (hubungan & perasaan)',TAG='N3 + N2 (fokus N2)',V=V,NSTART=5,VOCAB_HEADER='N3 ×5 + N2 ×20 · abu-abu ※ = N2',
BUNPOU=[
dict(n='～くせに',lv='N3',form='普通形 / Nの + くせに',arti='padahal (nada kritik/kesal).',ex='知{し}っているくせに、教{おし}えてくれなかった。',id='Padahal tahu, dia tidak memberi tahu.'),
dict(n='～からといって',lv='N2',form='普通形 + からといって～ない',arti='meski ..., bukan berarti ...',ex='親{した}しいからといって、何{なん}でも言{い}っていいわけではない。',id='Meski akrab, bukan berarti boleh bilang apa saja.'),
dict(n='～ばかりか',lv='N2',form='普通形 + ばかりか～も',arti='bukan hanya ..., bahkan juga ...',ex='彼{かれ}は謝{あやま}らないばかりか、私{わたし}を責{せ}めた。',id='Dia bukan hanya tak minta maaf, bahkan menyalahkan saya.')],
PRACTICE_A=['自分{じぶん}が悪{わる}いくせに、人{ひと}のせいにする。','友{とも}だちだからといって、迷惑{めいわく}をかけてはいけない。'],
PRACTICE_B=['Dia bukan hanya tidak minta maaf, bahkan marah.','Padahal dia tahu, dia pura-pura tidak tahu.'],
STORY='[w:性格]のいい友だちと[w:喧嘩]をした。私は[w:我慢]できず、[w:態度]が悪かった。自分が悪い[g:くせに]、[w:相手]のせいにしたのだ。[w:反省]し、[w:後悔]した。私は彼の[w:気持ち]を[w:誤解]し、彼は[w:納得]できない様子だった。[w:親しい][g:からといって][w:遠慮]しなくていいわけではないのに、私は[w:配慮]が足りず、[w:迷惑]をかけた[g:ばかりか]、[w:信頼]まで失いかけた。それでも彼は[w:不満]を言わず、[w:不安]な私を[w:励まし]、[w:慰め]てくれた。[w:同情]だけでなく、[w:尊敬]している。[w:緊張]しながら謝ると、[w:嫌がる]どころか笑ってくれた。[w:自慢]の友だちに[w:感謝]している。',
STORY_ID='Aku bertengkar dengan teman yang baik hati. Tak tahan menahan diri, sikapku buruk. Padahal aku yang salah, aku malah menyalahkannya. Aku introspeksi dan menyesal. Aku salah paham pada perasaannya, dan dia tampak tak bisa menerimanya. Meski akrab, bukan berarti tak perlu segan, tapi aku kurang perhatian, bukan hanya merepotkan, kepercayaannya nyaris hilang. Namun dia tak mengeluh, menyemangati dan menghibur aku yang cemas. Bukan sekadar simpati, aku menghormatinya. Saat aku minta maaf dengan gugup, dia bukannya tidak suka, malah tertawa. Aku bersyukur punya teman yang kubanggakan.',
READ=[5,6,7,8,10,11,17,24],MEAN=[13,14,18,20,22],WRITE=[(12,['後梅','侯悔','後侮']),(21,['不案','木安','不宴']),(23,['相乎','想手','相平'])],BQ=BQ,DQ=DQ)
