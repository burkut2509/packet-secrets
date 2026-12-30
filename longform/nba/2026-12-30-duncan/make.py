import json, os
H = os.path.dirname(os.path.abspath(__file__))
D = dict(team='SAS', num='21', surname='DUNCAN', skin='dark')
DW = dict(team='WF', num='21', surname='DUNCAN', skin='dark')
DR = dict(team='SAS', num='50', surname='ROBINSON', skin='dark', bald=True)
TP = dict(team='SAS', num='9', surname='PARKER', skin='medium')
MG = dict(team='SAS', num='20', surname='GINOBILI', skin='light', hair='#3B2A1E')
AJ = dict(team='SAS', num='6', surname='JOHNSON', skin='dark', bald=True)
KL = dict(team='SAS', num='2', surname='LEONARD', skin='dark')
KM = dict(team='NJN', num='6', surname='MARTIN', skin='dark')
BW = dict(team='DET', num='3', surname='WALLACE', skin='dark')
LBc = dict(team='CLE', num='23', surname='JAMES', skin='dark')
LBm = dict(team='MIA', num='6', surname='JAMES', skin='dark')
SB = dict(team='MIA', num='31', surname='BATTIER', skin='light', bald=True)
GEN = dict(team='GEN', skin='dark')
TR = [dict(y=str(y)) for y in (1999, 2003, 2005, 2007, 2014)]
def R(p, name, role=None): return dict(p, name=name, **({'role': role} if role else {}))
G = []
def s(say, card, show=None, **k):
    g = dict(say=say, card=card, **k)
    if show: g['show'] = show
    G.append(g)

# ---- hook
s("İki bin üç NBA finali, altıncı maç. Son çeyrekte Spurs beş dakika içinde üst üste 19 sayı atıyor ve New Jersey'yi 88-77 yeniyor.",
  dict(k='shot', player=D, **{'def': KM}, head='15 HAZİRAN 2003 · FİNAL 6. MAÇ', big='19-0<br>SERİ', size=150,
       board=dict(a='SAS', b=['#002A60', '#CD1041'], an='SAS', bn='NJN', sa=88, sb=77, per='MAÇ SONU')))
s("O gece Tim Duncan'ın satırı şöyle: 21 sayı, 20 ribaunt, 10 asist ve 8 blok. Bu galibiyet, şampiyonluğu getiriyor.",
  dict(k='bars', head='TIM DUNCAN · 15 HAZİRAN 2003', items=[dict(v=21, l='sayı'), dict(v=20, l='ribaunt'), dict(v=10, l='asist'), dict(v=8, l='blok', hl=True)]))
s("Ama bu adam, on dört yaşına kadar basketbol oynamamıştı bile. Çocukken tek bir hayali vardı: olimpiyatlarda yüzmek.",
  dict(k='big', head='14 YAŞINA KADAR', big='BİR YÜZÜCÜ', art='pool'))
s("Bir kasırga, bir havuz ve bir kura çekimi. Peki yüzücü olmak isteyen bu çocuk, nasıl oldu da NBA'in en çok kazanan oyuncularından biri oldu?",
  dict(k='title', kicker='nba1o1 · EFSANELER', title='TIM<br>DUNCAN', sub='Sessiz efsane, beş yüzük', player=D, pose='stand'))

# ---- 1
s("Birinci bölüm: Havuzdan potaya.", dict(k='chapter', n=1, title='HAVUZDAN<br>POTAYA', art='pool'))
s("Duncan, yirmi beş Nisan bin dokuz yüz yetmiş altıda, ABD Virjin Adaları'nda, St. Croix'da doğdu.",
  dict(k='big', head='DOĞUM', big='ST. CROIX', sub='ABD Virjin Adaları', art=dict(k='calendar', m='NİSAN', d='25', y='1976')),
  show="Duncan, 25 Nisan 1976'da ABD Virjin Adaları'nda, St. Croix'da doğdu.")
s("Çocukken yüzücüydü ve iyi bir yüzücüydü. Hedefi olimpiyatlardı.",
  dict(k='walk', bg='street', head='İLK HAYAL', big='OLİMPİYAT', sub='yüzme', player=GEN))
s("Ama bin dokuz yüz seksen dokuzda Hugo Kasırgası adayı vurdu ve adadaki tek olimpik havuzu yıktı.",
  dict(k='big', head='1989', big='HUGO<br>KASIRGASI', sub='adanın tek olimpik havuzu yıkıldı', art='storm'),
  show="Ama 1989'da Hugo Kasırgası adayı vurdu ve adadaki tek olimpik havuzu yıktı.")
s("Denizde antrenman yapmayı denedi, ama olmadı. Ve yüzmeyi bıraktı.",
  dict(k='walk', bg='street', away=True, head='HAVUZ YOK', big='YÜZME BİTTİ', player=GEN))
s("On dört yaşında, eniştesinin yardımıyla basketbola başladı.",
  dict(k='dribble', bg='street', player=dict(GEN, num='21'), head='14 YAŞINDA', big='İLK TOP'))
s("Birkaç yıl sonra adaya gelen bir karma takımda Wake Forest'lı oyuncu Chris King vardı. Adadaki bu uzun genç, King'in dikkatini çekti.",
  dict(k='duel', bg='street', head='ADADA BİR MAÇ', big='CHRIS KING<br>VE DUNCAN', size=96, a=dict(team='WF', skin='dark'), b=dict(GEN, num='21')))
s("King bunu koçuna anlattı. Koç Dave Odom da adaya uçtu ve Duncan'ı Wake Forest'a aldı.",
  dict(k='route', head='ST. CROIX → WAKE FOREST', stops=[dict(x=1450, y=640, t='ST. CROIX', s='Virjin Adaları'), dict(x=520, y=430, t='WAKE FOREST', s='Kuzey Karolina')]))
s("Duncan üniversitede dört yıl kaldı. Erken NBA'e geçmedi, bin dokuz yüz doksan yedide okulunu bitirip mezun oldu.",
  dict(k='dribble', player=DW, head='WAKE FOREST · 1993-97', big='DÖRT YIL<br>+ DİPLOMA'),
  show="Duncan üniversitede dört yıl kaldı. Erken NBA'e geçmedi, 1997'de okulunu bitirip mezun oldu.")
s("Orada da 21 numarayı giydi. Bu numarayı, ona basketbolu öğreten eniştesi için seçmişti.",
  dict(k='big', head='NEDEN 21?', big='ENİŞTESİ<br>İÇİN', art=dict(k='jersey', team='WF', name='DUNCAN', num='21')))
s("Ve o yaz, bütün NBA onun hangi takıma gideceğini bekliyordu.", dict(k='walk', head='1997 YAZI', big='SIRADA NBA', player=DW))

# ---- 2
s("İkinci bölüm: Bir sakatlık ve bir kura.", dict(k='chapter', n=2, title='BİR SAKATLIK,<br>BİR KURA', player=D, pose='dribA'))
s("Doksan altı doksan yedi sezonunda San Antonio'nun yıldızı David Robinson, sakatlıklar yüzünden sadece altı maç oynayabildi.",
  dict(k='bench', head='1996-97 · DAVID ROBINSON', big='SADECE<br>6 MAÇ', size=120, player=DR),
  show="1996-97 sezonunda San Antonio'nun yıldızı David Robinson, sakatlıklar yüzünden sadece 6 maç oynayabildi.")
s("Spurs o sezonu 20 galibiyet ve 62 yenilgiyle bitirdi.",
  dict(k='stats', head='1996-97 SPURS', items=[dict(v='20', l='galibiyet'), dict(v='62', l='yenilgi')], art=dict(k='jersey', team='SAS', name='SPURS', num='20')))
s("Kötü sezon onları kuraya soktu. Ve kura, onlara bir numaralı seçim hakkını verdi.",
  dict(k='big', head='1997 DRAFT KURASI', big='1 NUMARA', size=150, art=dict(k='medal', t='1', c='#22252A')))
s("Spurs, bin dokuz yüz doksan yedi draftında ilk sırada Tim Duncan'ı seçti.",
  dict(k='roster', head='1997 DRAFTI · 1. SIRA', items=[R(DR, 'ROBINSON', 'pivot'), R(D, 'DUNCAN', 'yeni')]),
  show="Spurs, 1997 draftında ilk sırada Tim Duncan'ı seçti.")
s("Artık sahada iki uzun vardı: Robinson ve Duncan. Onlara İkiz Kuleler dendi.",
  dict(k='cheer', head='TWIN TOWERS', big='İKİZ<br>KULELER', players=[DR, D], confetti=False))
s("Robinson pivotta kaldı, Duncan yanında güçlü forvet oynadı. İki uzun birlikte, rakiplerin pota altını kapattı.",
  dict(k='dribble', player=D, **{'def': GEN}, head='YENİ DÜZEN', big='İKİ UZUN<br>BİR POTA'))
s("Çaylak Duncan maç başına 21,1 sayı, 11,9 ribaunt ve 2,5 blokla oynadı.",
  dict(k='stats', head='1997-98 · ÇAYLAK SEZON', items=[dict(v='21,1', l='sayı / maç'), dict(v='11,9', l='ribaunt / maç'), dict(v='2,5', l='blok / maç')], art=dict(k='jersey', team='SAS', name='DUNCAN', num='21')))
s("Sonuç: 20 galibiyetlik takım, bir yılda 56 galibiyete çıktı. Tam 36 galibiyet fark. Bir çaylak ve sağlığına kavuşan Robinson, takımı bir yılda ligin üst sıralarına taşıdı.",
  dict(k='bars', head='SPURS · GALİBİYET', items=[dict(v=20, l='1996-97'), dict(v=56, l='1997-98 · Duncan', hl=True)]))
s("Ve sezon sonunda yılın çaylağı seçildi.",
  dict(k='big', head='YILIN ÇAYLAĞI · 1998', big='TIM DUNCAN', size=130, art='star'))
s("Yine de sorulan soru aynıydı: Bu sessiz çocuk, bir şampiyonluk takımının lideri olabilir miydi?",
  dict(k='big', head='SORU', big='LİDER Mİ?', art='q'))

# ---- 3
s("Üçüncü bölüm: Kısa sezon, ilk yüzük.", dict(k='chapter', n=3, title='KISA SEZON,<br>İLK YÜZÜK', art='ring'))
s("Doksan dokuz sezonu lokavt yüzünden 82 maç yerine 50 maç oynandı.",
  dict(k='big', head='1998-99 · LOKAVT', big='82 → 50', size=160, sub='maç', art=dict(k='calendar', m='OCAK', d='20', y='1999')),
  show="1999 sezonu lokavt yüzünden 82 maç yerine 50 maç oynandı.")
s("Spurs 37 galibiyet, 13 yenilgiyle ligin en iyi derecesini paylaştı.",
  dict(k='stats', head='1998-99 SPURS', items=[dict(v='37', l='galibiyet'), dict(v='13', l='yenilgi')], art='trophy'))
s("Finalde karşılarında New York Knicks vardı.", dict(k='duel', head='1999 NBA FİNALİ', big='SPURS –<br>KNICKS', a=D, b=dict(team='NYK', skin='dark')))
s("Beşinci maç, Madison Square Garden. Spurs seride 3-1 önde, ama skor çok yakın.",
  dict(k='clock', head='5. MAÇ · NEW YORK', big='SON<br>DAKİKA', **{'from': 60, 'to': 47}, board=dict(a='SAS', b='NYK', sa=76, sb=77, per='4. ÇEYREK', clock='0:47')),
  show="Beşinci maç, Madison Square Garden. Spurs seride 3-1 önde, ama skor çok yakın.")
s("Bitime 47 saniye kala Avery Johnson dip çizgiden şutu atıyor: 78-77.",
  dict(k='shot', player=AJ, **{'def': dict(team='NYK', skin='dark')}, head='47 SANİYE KALA', big='AVERY<br>JOHNSON', size=110,
       board=dict(a='SAS', b='NYK', sa=[76, 78], sb=77, per='4. ÇEYREK', clock='0:47', at=2.6)))
s("Duncan o gece 31 sayı attı. Spurs ilk şampiyonluğunu kazandı ve Duncan finallerin en değerli oyuncusu seçildi.",
  dict(k='cheer', trophy=1, head='1999 · FINALS MVP', big='31 SAYI', size=150, players=[DR, D]))
s("Spurs o pleyofta sadece iki maç kaybetti: 15 galibiyet, 2 yenilgi.",
  dict(k='stats', head='1999 PLEYOFLARI', items=[dict(v='15', l='galibiyet'), dict(v='2', l='yenilgi')], art='ring'))
s("Bu, eski bir ABA takımının kazandığı ilk NBA şampiyonluğuydu. Ama kimse bunun sadece bir başlangıç olduğunu bilmiyordu.",
  dict(k='trophies', head='ŞAMPİYONLUKLAR', items=TR, on=1))

# ---- 4
s("Dördüncü bölüm: Zirve ve bir veda.", dict(k='chapter', n=4, title='ZİRVE VE<br>BİR VEDA', player=D, pose='shoot'))
s("Duncan iki bin iki ve iki bin üçte, üst üste iki kez normal sezonun MVP'si seçildi.",
  dict(k='timeline', head='MVP SEZONLARI', items=[dict(y='2002', t='MVP'), dict(y='2003', t='MVP')]),
  show="Duncan 2002 ve 2003'te, üst üste iki kez normal sezonun MVP'si seçildi.")
s("Oyunu gösterişli değildi. Panyaya vurduğu şut, sağlam pivot ayağı, doğru pas.",
  dict(k='shot', player=D, **{'def': GEN}, head='OYUN TARZI', big='TAHTADAN<br>ŞUT'))
s("Bu yüzden ona The Big Fundamental dendi. Yani temel hareketlerin ustası.",
  dict(k='big', head='LAKABI', big='"THE BIG<br>FUNDAMENTAL"', size=100, sub='temel hareketlerin ustası', art=dict(k='jersey', team='SAS', name='DUNCAN', num='21')))
s("İki bin üç finalinde rakip New Jersey Nets'ti. Ve bu final, David Robinson'ın son serisiydi.",
  dict(k='duel', head='2003 NBA FİNALİ', big='SPURS –<br>NETS', a=DR, b=KM),
  show="2003 finalinde rakip New Jersey Nets'ti. Ve bu final, David Robinson'ın son serisiydi.")
s("Spurs seride 3-2 öndeydi. Bir galibiyet daha, şampiyonluk demekti.",
  dict(k='big', head='2003 FİNALİ · 6. MAÇ', big='SERİ 3-2', size=150, sub='bir galibiyet kaldı', art=dict(k='calendar', m='HAZİRAN', d='15', y='2003')))
s("Altıncı maçın son çeyreğinde Spurs beş dakikada üst üste 19 sayı attı.",
  dict(k='dribble', player=D, **{'def': KM}, head='5 DAKİKA', big='19-0',  size=170,
       board=dict(a='SAS', b=['#002A60', '#CD1041'], an='SAS', bn='NJN', sa=88, sb=77, per='MAÇ SONU')))
s("Savunmada ise Duncan sekiz blok yaptı.",
  dict(k='shot', player=KM, **{'def': D}, miss=True, head='SAVUNMA', big='8 BLOK', size=150))
s("Robinson kariyerinin son maçını bir şampiyonlukla bitirdi.",
  dict(k='cheer', trophy=1, head='DAVID ROBINSON · SON MAÇ', big='ŞAMPİYON<br>VEDA', size=130, players=[DR, D]))
s("Duncan ikinci kez finallerin en değerli oyuncusu oldu. Ama artık yanında yeni bir kadro vardı.",
  dict(k='trophies', head='ŞAMPİYONLUKLAR', items=TR, on=2))

# ---- 5
s("Beşinci bölüm: Üçlü ve hanedan.", dict(k='chapter', n=5, title='ÜÇLÜ VE<br>HANEDAN', player=D, pose='cheer'))
s("Fransız oyun kurucu Tony Parker ve Arjantinli Manu Ginobili. Koç ise Gregg Popovich. Parker hızıyla savunmayı açıyor, Ginobili beklenmedik paslarla oyunu değiştiriyor, Duncan ise pota altını tutuyordu.",
  dict(k='roster', head='SPURS · KOÇ: GREGG POPOVICH', items=[R(TP, 'PARKER', 'hız'), R(D, 'DUNCAN', 'pota altı'), R(MG, 'GINOBILI', 'yaratıcılık')]))
s("İki bin beş finalinde rakip, bir önceki yılın şampiyonu Detroit Pistons'tı.",
  dict(k='duel', head='2005 NBA FİNALİ', big='SPURS –<br>PISTONS', a=D, b=BW),
  show="2005 finalinde rakip, bir önceki yılın şampiyonu Detroit Pistons'tı.")
s("Seri yedinci maça gitti. Ve Duncan o maçta üst üste sekiz şutu kaçırdı.",
  dict(k='shot', player=D, **{'def': BW}, miss=True, head='7. MAÇ', big='8 ŞUT<br>ÜST ÜSTE<br>KAÇTI', size=100))
s("Ama son çeyrekte oyunu ele aldı. 25 sayı, 11 ribaunt ve 81-74'lük galibiyet.",
  dict(k='shot', player=D, **{'def': BW}, head='SON ÇEYREK', big='25 SAYI<br>11 RİBAUNT', size=110,
       board=dict(a='SAS', b='DET', sa=81, sb=74, per='MAÇ SONU')),
  show="Ama son çeyrekte oyunu ele aldı: 25 sayı, 11 ribaunt ve 81-74 galibiyet.")
s("Duncan üçüncü kez finallerin en değerli oyuncusu seçildi.",
  dict(k='cheer', trophy=1, head='2005 · 3. FINALS MVP', big='81-74', size=170, players=[TP, D, MG]))
s("İki bin yedide ise genç LeBron James'li Cleveland karşılarındaydı. LeBron ilk kez finalde oynuyordu.",
  dict(k='duel', head='2007 NBA FİNALİ', big='SPURS –<br>CAVALIERS', size=100, a=D, b=LBc),
  show="2007'de ise genç LeBron James'li Cleveland karşılarındaydı. LeBron ilk kez finalde oynuyordu.")
s("Spurs seriyi 4-0 kazandı. Finallerin en değerli oyuncusu bu kez Tony Parker oldu.",
  dict(k='cheer', trophy=1, head='2007 · 4-0', big='TONY PARKER<br>FINALS MVP', size=100, players=[TP]))
s("Dokuz yılda dört şampiyonluk. Ve sonra, uzun bir sessizlik.",
  dict(k='trophies', head='9 YILDA 4 ŞAMPİYONLUK', items=TR, on=4))
s("Spurs birkaç sezon finale çıkamadı. Duncan otuzlu yaşlarının ortasındaydı. Herkes, bu çağın bittiğini düşünüyordu.",
  dict(k='bench', head='2008-2012', big='BİTTİ Mİ?', size=150, player=D))

# ---- 6
s("Altıncı bölüm: Bir kaçan şut ve rövanş.", dict(k='chapter', n=6, title='KAÇAN ŞUT<br>VE RÖVANŞ', player=D, pose='follow'))
s("İki bin on üç finalinde Spurs, Miami Heat'e karşı şampiyonluğa çok yaklaştı, ama seri yedinci maça gitti.",
  dict(k='duel', head='2013 NBA FİNALİ', big='SPURS –<br>HEAT', a=D, b=LBm),
  show="2013 finalinde Spurs, Miami Heat'e karşı şampiyonluğa çok yaklaştı, ama seri yedinci maça gitti.")
s("Altıncı maçta Spurs seride 3-2 öndeydi. Bitime 28 saniye kala da skorda beş sayı öndeydi.",
  dict(k='clock', head='2013 FİNALİ · 6. MAÇ', big='5 SAYI<br>ÖNDE', **{'from': 28, 'to': 6}, board=dict(a='SAS', b='MIA', sa=94, sb=89, per='4. ÇEYREK', clock='0:28')))
s("Ama 5,2 saniye kala Ray Allen üçlüğü attı. Maç uzadı ve Miami kazandı.",
  dict(k='shot', player={'team': 'MIA', 'num': '34', 'surname': 'ALLEN', 'skin': 'dark', 'bald': True}, **{'def': D}, head='5,2 SANİYE KALA', big='RAY ALLEN', size=130))
s("Yedinci maçın sonlarında Miami iki sayı önde. Duncan, Shane Battier'nin önünde potaya yakın bir şut atıyor.",
  dict(k='dribble', player=D, **{'def': SB}, head='7. MAÇ · SON DAKİKALAR', big='İKİ SAYI<br>GERİDE', size=110,
       board=dict(a='SAS', b='MIA', sa=88, sb=90, per='4. ÇEYREK')))
s("Top dışarı çıkıyor. Ardından gelen dokunuş da girmiyor. Miami 95-88 kazanıyor.",
  dict(k='shot', player=D, **{'def': SB}, miss=True, head='KAÇTI', big='95-88', size=170,
       board=dict(a='SAS', b='MIA', sa=88, sb=[90, 95], per='MAÇ SONU', at=2.6)))
s("Duncan sonra en çok bu anı unutamadığını söyledi: eşitliği getirecek basit bir şutu kaçırmak.",
  dict(k='bench', head='MAÇTAN SONRA', big='"KAÇAN<br>BASİT ŞUT"', size=110, player=D))
s("Bir yıl sonra, iki bin on dörtte, final yine aynı rakiple oynandı.",
  dict(k='duel', head='2014 NBA FİNALİ', big='YİNE<br>HEAT', size=140, a=D, b=LBm),
  show="Bir yıl sonra, 2014'te, final yine aynı rakiple oynandı.")
s("Bu kez Spurs seriyi 4-1 kazandı ve beşinci maçı 104-87 bitirdi.",
  dict(k='dribble', player=TP, **{'def': LBm}, head='2014 · 5. MAÇ', big='104-87', size=170,
       board=dict(a='SAS', b='MIA', sa=104, sb=87, per='MAÇ SONU')))
s("Finallerin en değerli oyuncusu genç Kawhi Leonard'dı. Bir yıl önce elinden kaçan kupa, bu kez aynı rakibe karşı geldi ve Duncan beşinci yüzüğünü taktı.",
  dict(k='cheer', trophy=1, head='2014 · FINALS MVP: KAWHI LEONARD', big='5. YÜZÜK', size=150, players=[KL, D, TP, MG]))
s("İlk ve son şampiyonluğu arasında on beş yıl vardı.",
  dict(k='trophies', head='1999 → 2014 · 15 YIL', items=TR, on=5, ring=True))
s("Bu kadar uzun bir aralıkla kazanmak, kolay bir iş değildi. Peki tek bir formayla nereye kadar gidilebilirdi?",
  dict(k='big', head='SORU', big='TEK FORMA', art='q'))

# ---- legacy
s("Miras.", dict(k='chapter', n=7, title='MİRAS', player=D, pose='stand'))
s("Duncan on bir Temmuz iki bin on altıda emekli olduğunu açıkladı. On dokuz sezonun hepsini Spurs'te geçirmişti.",
  dict(k='walk', away=True, head='11 TEMMUZ 2016', big='19 SEZON<br>TEK TAKIM', size=120, player=D),
  show="Duncan 11 Temmuz 2016'da emekli olduğunu açıkladı. 19 sezonun hepsini Spurs'te geçirmişti.")
s("Kırk yaşındaydı. Koçu Gregg Popovich ile on dokuz sezonun hepsinde birlikte çalışmıştı.",
  dict(k='big', head='19 SEZON · AYNI KOÇ', big='GREGG<br>POPOVICH', size=120, sub='40 yaşında veda', art='ring'))
s("26.496 sayı, 15.091 ribaunt ve 3.020 blok. Hepsi tek bir formayla.",
  dict(k='stats', head='KARİYER · TEK FORMA', items=[dict(v='26.496', l='sayı'), dict(v='15.091', l='ribaunt'), dict(v='3.020', l='blok')], art='ball'))
s("1.392 normal sezon maçında ortalaması 19 sayı ve neredeyse 11 ribaunttu.",
  dict(k='bars', head='KARİYER ORTALAMASI · 1.392 MAÇ', dec=1, items=[dict(v=19.0, l='sayı'), dict(v=10.8, l='ribaunt', hl=True), dict(v=2.2, l='blok')]))
s("15 kez All-Star, 15 kez All-NBA ve 15 kez yılın savunma takımlarına seçildi.",
  dict(k='bars', head='HER BİRİ 15 KEZ', items=[dict(v=15, l='All-Star'), dict(v=15, l='All-NBA'), dict(v=15, l='Savunma takımı', hl=True)]))
s("Tek bir takımla bin normal sezon galibiyetine ulaşan ilk oyuncu oldu.",
  dict(k='big', head='TEK TAKIMLA', big='1.000+<br>GALİBİYET', size=130, sub='bunu yapan ilk oyuncu', art='trophy'))
s("Parker ve Ginobili ile birlikte, NBA tarihinin en çok kazanan üçlüsü oldular.",
  dict(k='cheer', head='EN ÇOK KAZANAN ÜÇLÜ', big='PARKER<br>DUNCAN<br>GINOBILI', size=90, players=[TP, D, MG], confetti=False))
s("Spurs, on sekiz Aralık iki bin on altıda 21 numaralı formasını emekliye ayırdı.",
  dict(k='big', head='18 ARALIK 2016', big='21', size=220, sub='forma emekliye ayrıldı', art=dict(k='jersey', team='SAS', name='DUNCAN', num='21')),
  show="Spurs, 18 Aralık 2016'da 21 numaralı formasını emekliye ayırdı.")
s("İki bin yirmi sınıfıyla da Basketbol Onur Listesi'ne, yani Hall of Fame'e seçildi.",
  dict(k='big', head='2020 SINIFI', big='HALL OF FAME', sub='Basketbol Onur Listesi', art='star'),
  show="2020 sınıfıyla da Basketbol Onur Listesi'ne, yani Hall of Fame'e seçildi.")
s("Ama belki en büyük mirası şu: Bağırmadan, gösteriş yapmadan, her gece aynı temel hareketlerle kazanmak. Maçtan sonra az konuşan, ama sahada hep orada olan bir lider.",
  dict(k='shot', player=D, **{'def': GEN}, head='MİRAS', big='SESSİZ<br>EFSANE', size=130))
s("Bir kasırga onu havuzdan çıkardı. Basketbol ise onu on dokuz yıl boyunca bırakmadı.",
  dict(k='walk', head='HAVUZDAN POTAYA', big='19 YIL', size=170, player=D))
s("Sence Duncan'ın en büyük anı hangisi: doksan dokuzdaki ilk yüzük mü, iki bin üçteki altıncı maç mı, yoksa iki bin on dördün rövanşı mı? Yorumlara yaz.",
  dict(k='bullets', head='SENCE HANGİSİ?', items=['1999: İlk yüzük', '2003: 6. maç', '2014: Rövanş'], art='q'),
  show="Sence Duncan'ın en büyük anı hangisi: 1999'daki ilk yüzük mü, 2003'teki altıncı maç mı, yoksa 2014'ün rövanşı mı? Yorumlara yaz.")
s("Efsaneler serisinin sonraki bölümleri için kanala abone ol.",
  dict(k='dribble', player=D, head='nba1o1', big='ABONE OL', size=150, sub='Efsaneler serisi devam ediyor'))

S = dict(channel='nba', title='Tim Duncan: Sessiz Efsane, Beş Yüzük', intro_chapter='Giriş', right='EFSANELER',
         squeeze=0.16, tempo=1.06, gap=[0.04, 0.12], engine=2, seed=3,
         thumb=dict(kicker='TIM DUNCAN', title='14 YAŞINA<br>KADAR<br>YÜZÜCÜ', size=170, sub='SONRA 5 YÜZÜK', player=D, pose='shoot', y=760, s=1.95),
         sources=[
  "https://en.wikipedia.org/wiki/Tim_Duncan",
  "https://www.nba.com/spurs/tim-duncan-elected-naismith-memorial-basketball-hall-fame",
  "https://thescore.com/nba/news/1056337",
  "https://www.foxsports.com/stories/nba/how-a-hurricane-helped-get-tim-duncan-to-wake-forest-and-into-basketball-history",
  "https://www.nba.com/news/legendary-moments-history-tim-duncan-rookie-year",
  "https://www.cbsnews.com/news/duncan-named-nbas-best-rookie/",
  "https://airalamo.com/2017/07/25/san-antonio-spurs-season-review-1996-97",
  "https://www.nba.com/news/archive-75-david-robinson",
  "https://www.cbsnews.com/news/spurs-win-first-nba-title",
  "https://en.wikipedia.org/wiki/1999_NBA_Finals",
  "https://www.upi.com/Sports_News/2003/06/16/Duncan-carries-Spurs-to-second-NBA-title/93781055756325/",
  "https://www.cbsnews.com/news/admiral-rides-out-on-spurs-win",
  "https://airalamo.com/2020/03/14/san-antonio-spurs-tim-duncans-quadruple-double",
  "https://www.cbsnews.com/news/duncan-spurs-san-antonio-to-title",
  "https://en.wikipedia.org/wiki/2007_NBA_Finals",
  "https://www.deseret.com/2007/6/15/20024739/4-gone-conclusion-spurs-win-third-title-in-five-years",
  "https://www.si.com/nba/2013/06/21/tim-duncan-san-antonio-spurs-miami-heat-2013-nba-finals",
  "https://www.nbcsports.com/nba/news/heat-beat-spurs-in-epic-game-7-to-win-2013-nba-title",
  "https://www.npr.org/sections/thetwo-way/2014/06/15/322397579/spurs-beat-the-heat-to-take-home-nba-title",
  "https://www.si.com/nba/2015/11/02/san-antonio-spurs-duncan-parker-ginobili-winningest-trio",
  "https://www.nba.com/spurs/tim-duncan-announces-retirement",
  "https://www.nba.com/news/san-antonio-spurs-retire-tim-duncan-no-21-december"],
         segments=G)
json.dump(S, open(os.path.join(H, 'script.json'), 'w'), ensure_ascii=False, indent=1)
print(len(G), 'segments', sum(len(g['say'].split()) for g in G), 'words')
