import json, os
H = os.path.dirname(os.path.abspath(__file__))
K8 = dict(team='LAL', num='8', surname='BRYANT', skin='dark', hair='#1b1209')
K8b = dict(team='LAL', num='8', surname='BRYANT', skin='dark', bald=True)
K24 = dict(team='LAL', num='24', surname='BRYANT', skin='dark', bald=True)
KID = dict(team='GEN', skin='dark', hair='#1b1209')
HS = dict(team=['#7A1F2B', '#FFFFFF'], skin='dark', hair='#1b1209')
SHAQ = dict(team='LAL', num='34', surname="O'NEAL", skin='dark', bald=True, wide=62)
GAS = dict(team='LAL', num='16', surname='GASOL', skin='light', hair='#2a2018')
G = lambda t, sk='dark', **k: dict(team=t, skin=sk, **k)
TR = [dict(y=str(y)) for y in (2000, 2001, 2002, 2009, 2010)]
med = lambda t, c='#552583': dict(k='medal', t=t, c=c)
sh = lambda p, d=None, **k: dict(k='shot', player=p, **({'def': d} if d else {}), **k)
dr = lambda p, d=None, **k: dict(k='dribble', player=p, **({'def': d} if d else {}), **k)
S = []
def a(say, card, show=None, **x):
    s = dict(say=say, card=card); 
    if show: s['show'] = show
    s.update(x); S.append(s)

# ---------- hook
a("Yirmi iki Ocak iki bin altı. Lakers, Toronto karşısında on sekiz sayı geride.",
  dr(K8b, G('TOR', 'medium'), head='22 OCAK 2006 · 3. ÇEYREK', big='18 SAYI<br>GERİDE', size=130),
  "22 Ocak 2006. Lakers, Toronto karşısında 18 sayı geride.")
a("Gecenin sonunda tek bir oyuncu, tek başına 81 sayı atmıştı.",
  sh(K8b, G('TOR', 'medium'), head='GECENİN SONU', big='81 SAYI', size=170))
a("Bu, NBA tarihinin ikinci en yüksek skoruydu ve tam yirmi yıl boyunca öyle kaldı.",
  dict(k='bars', head='TEK MAÇTA EN ÇOK SAYI · 2006-2026', items=[dict(v=100, l='CHAMBERLAIN 1962'), dict(v=81, l='BRYANT 2006', hl=1), dict(v=78, l='CHAMBERLAIN 1961'), dict(v=73, l='THOMPSON 1978')]),
  "Bu, NBA tarihinin ikinci en yüksek skoruydu ve tam 20 yıl boyunca öyle kaldı.")
a("Bu video, Kobe Bryant'ın hikâyesi.",
  dict(k='player', head='EFSANELER', name='Kobe Bryant', surname='BRYANT', num='24', team='LAL', c1='#552583', c2='#FDB927', skin='dark', sub='1978, Philadelphia · Shooting guard'))
a("Liseden doğrudan NBA'e gelen on yedi yaşındaki bir çocuk, nasıl beş şampiyonluk ve bu geceye ulaştı?",
  dict(k='big', head='SORU', big='17 YAŞINDAN<br>5 YÜZÜĞE', size=120, art='q'),
  "Liseden doğrudan NBA'e gelen 17 yaşındaki bir çocuk, nasıl beş şampiyonluk ve bu geceye ulaştı?")
a("Cevap, bir çaylağın dört kötü şutuyla başlıyor.",
  dict(k='trophies', head='5 ŞAMPİYONLUK · AMA ÖNCE…', items=TR))

# ---------- ch1
a("Birinci bölüm: İtalya'dan Philadelphia'ya.",
  dict(k='chapter', n=1, title="İTALYA'DAN<br>PHILADELPHIA'YA", player=KID, pose='dribA'))
a("Kobe Bryant, bin dokuz yüz yetmiş sekizde Philadelphia'da doğdu.",
  dict(k='big', head='DOĞUM', big='PHILADELPHIA', size=130, sub='Pennsylvania', art=dict(k='calendar', m='AĞUSTOS', d='23', y='1978')),
  "Kobe Bryant, 1978'de Philadelphia'da doğdu.")
a("Babası da bir basketbolcuydu ve NBA'de oynamıştı.",
  dict(k='dribble', head='BABA', big='JOE<br>BRYANT', player=G('GEN', 'dark', num='', hair='#1b1209')))
a("Kobe altı yaşındayken babası kariyerine İtalya'da devam etti ve aile oraya taşındı.",
  dict(k='route', head='ÇOCUKLUK', stops=[dict(x=380, y=470, t='PHILADELPHIA', s='ABD'), dict(x=1460, y=560, t='İTALYA', s='6 yaşında')]))
a("Kobe çocukluğunu İtalyan salonlarında, babasının maçlarını izleyerek geçirdi.",
  dict(k='bench', bg='street', head='İTALYA', big='SALONDA<br>BÜYÜDÜ', player=KID))
a("Yıllar sonra aile Philadelphia'ya geri döndü. Kobe artık İtalyanca da konuşuyordu.",
  dict(k='route', head='1991 · DÖNÜŞ', stops=[dict(x=1460, y=560, t='İTALYA', s=''), dict(x=380, y=470, t='PHILADELPHIA', s='Lower Merion')]))

a("Lower Merion Lisesi'nde Kobe, güneydoğu Pennsylvania tarihinin en çok sayı atan lise oyuncusu oldu.",
  dr(HS, G(['#3a3a3a', '#ffffff'], 'light'), head='LOWER MERION LİSESİ', big='BÖLGE<br>REKORU', size=130, sub='güneydoğu Pennsylvania · en çok sayı'))
a("Son yılında takımı 31 galibiyet, 3 yenilgiyle oynadı ve eyalet şampiyonluğunu kazandı.",
  dict(k='cheer', head='1996 · EYALET ŞAMPİYONU', big='LİSE<br>ŞAMPİYONU', players=[HS], trophy=1),
  "Son yılında (1996) takımı 31 galibiyet, 3 yenilgiyle oynadı ve eyalet şampiyonluğunu kazandı.")
a("Sonra herkesi şaşırtan kararı verdi: üniversiteye gitmeyecek, doğrudan NBA draftına girecekti.",
  dict(k='walk', head='1996 · KARAR', big='ÜNİVERSİTE<br>YOK', player=HS))
a("Peki on yedi yaşındaki bu çocuğu kim seçecekti?",
  dict(k='big', head='1996 NBA DRAFTI', big='KİM<br>SEÇECEK?', art='q'),
  "Peki 17 yaşındaki bu çocuğu kim seçecekti?")

# ---------- ch2
a("İkinci bölüm: On üçüncü sıra ve dört kötü şut.",
  dict(k='chapter', n=2, title='13. SIRA VE<br>DÖRT KÖTÜ ŞUT', player=K8, pose='dribB'))
a("Bin dokuz yüz doksan altı draftında on iki takım onu geçti.",
  dict(k='roster', head='1996 DRAFTI', items=[dict(G('GEN', 'medium', num='1'), name='1.'), dict(G('GEN', 'dark', num='2'), name='2.'), dict(G('GEN', 'light', num='12'), name='12.'), dict(G('CHA', 'dark', num='13'), name='13.', role='BRYANT')]),
  "1996 draftında 12 takım onu geçti.")
a("Charlotte Hornets onu on üçüncü sıradan seçti ve hemen Lakers'a takas etti.",
  dict(k='route', head='DRAFT GECESİ TAKAS', stops=[dict(x=1450, y=520, t='CHARLOTTE', s='13. sıra'), dict(x=420, y=600, t='LOS ANGELES', s='Lakers')]),
  "Charlotte Hornets onu 13. sıradan seçti ve hemen Lakers'a takas etti.")
a("Karşılığında Charlotte'a pivot Vlade Divac gitti.",
  dict(k='big', head='TAKAS', big='BRYANT ↔<br>DIVAC', size=130, art=dict(k='jersey', team='LAL', name='BRYANT', num='8')))
a("Kasım bin dokuz yüz doksan altıda sahaya çıktığında on sekiz yaşında ve yetmiş iki günlüktü.",
  dict(k='walk', head='3 KASIM 1996 · İLK MAÇ', big='18 YAŞ<br>72 GÜN', size=130, player=K8),
  "3 Kasım 1996'da sahaya çıktığında 18 yaşında ve 72 günlüktü.")
a("O gün NBA maçına çıkan en genç oyuncu oldu.",
  dict(k='big', head='O GÜN İÇİN', big='EN GENÇ', size=170, sub='NBA maçına çıkan en genç oyuncu', art=dict(k='medal', t='18', c='#552583')))
a("İlk sezonunda All-Star hafta sonundaki smaç yarışmasını kazandı. Ama takımda çoğunlukla yedek kulübesindeydi.",
  dict(k='dunk', head='1997 · SMAÇ YARIŞMASI', big='ŞAMPİYON', player=K8))
a("Sonra bin dokuz yüz doksan yedi pleyofunda, Utah Jazz'a karşı eleme maçı geldi.",
  dict(k='duel', head='1997 PLEYOFU · 5. MAÇ', big='LAKERS –<br>JAZZ', a=K8, b=G('UTA', 'dark', num='12')),
  "Sonra 1997 pleyofunda, Utah Jazz'a karşı eleme maçı geldi.")
a("Kobe kritik dakikalarda dört şut denedi. Dördü de çembere bile değmedi.",
  sh(K8, G('UTA', 'light'), miss=True, head='KRİTİK ANLAR', big='4 AIRBALL', size=150))
a("Lakers elendi. Çaylak Kobe, herkesin önünde başarısız olmuştu.",
  dict(k='bench', head='SONUÇ', big='LAKERS<br>ELENDİ', player=K8))
a("Yıllar sonra Kobe, bu gecenin onu şekillendirdiğini anlattı.",
  dict(k='big', head='KOBE SONRADAN', big='"BENİ<br>ŞEKİLLENDİRDİ"', size=110, art='mic'))
a("Hata yapmaktan korkmuyordu. Sadece bir dahaki şutu daha iyi atmak istiyordu.",
  sh(K8, head='ZİHNİYET', big='BİR SONRAKİ<br>ŞUT'))
a("Ama tek başına yetmiyordu. Ona bir ortak lazımdı ve o ortak zaten takımdaydı.",
  dict(k='duel', head='TAKIM ARKADAŞI', big='BRYANT +<br>?', a=K8, b=SHAQ))

# ---------- ch3
a("Üçüncü bölüm: Shaq ile üç yüzük.",
  dict(k='chapter', n=3, title="SHAQ İLE<br>ÜÇ YÜZÜK", player=K8, pose='shoot'))
a("Lakers'ın pivotu Shaquille O'Neal'dı. Kenarda ise koç Phil Jackson vardı.",
  dict(k='roster', head='LAKERS · KOÇ: PHIL JACKSON', items=[dict(SHAQ, name="O'NEAL", role='pivot'), dict(K8, name='BRYANT', role='guard')]))
a("Shaq potanın altında durdurulamıyordu. Kobe ise dışarıdan maçı bitiren oyuncuya dönüşüyordu.",
  dr(K8, G('GEN', 'medium'), head='İKİLİ', big='İÇERİDE SHAQ,<br>DIŞARIDA KOBE', size=96))
a("İki bin yılında Indiana Pacers'ı yenerek şampiyon oldular.",
  dict(k='cheer', trophy=1, head='2000 NBA FİNALİ', big='PACERS', sub='Şampiyon: Lakers', players=[SHAQ, K8]),
  "2000 yılında Indiana Pacers'ı yenerek şampiyon oldular.")
a("İki bin birde Philadelphia 76ers, iki bin ikide New Jersey Nets geldi.",
  dict(k='trophies', head='2000 · 2001 · 2002', items=TR, on=3),
  "2001'de Philadelphia 76ers, 2002'de New Jersey Nets geldi.")
a("Üç finalin üçünde de finallerin en değerli oyuncusu Shaq seçildi. Kobe takımın ikinci yıldızıydı.",
  dict(k='roster', head='2000-2002 · FINALS MVP', items=[dict(SHAQ, name="O'NEAL", role='3 × Finals MVP'), dict(K8, name='BRYANT', role='2. yıldız')]))
a("Kobe yirmi üç yaşında üç şampiyonluk yüzüğüne sahipti.",
  dict(k='big', head='23 YAŞINDA', big='3 YÜZÜK', size=170, art='ring'),
  "Kobe 23 yaşında üç şampiyonluk yüzüğüne sahipti.")
a("Ama iki yıldız arasındaki gerilim her yıl büyüdü.",
  dict(k='duel', head='GERİLİM', big='KİMİN<br>TAKIMI?', a=K8, b=SHAQ))
a("Lakers, iki bin dört finalini Detroit Pistons'a kaybetti.",
  dict(k='bench', head='2004 NBA FİNALİ', big='PISTONS<br>KAZANDI', player=K8),
  "Lakers, 2004 finalini Detroit Pistons'a kaybetti.")
a("O yaz Shaq, Miami Heat'e takas edildi. Takım artık tamamen Kobe'nindi.",
  dict(k='walk', away=True, head='2004 YAZI', big='SHAQ<br>MIAMI\'DE', player=SHAQ),
  "O yaz Shaq, Miami Heat'e takas edildi. Takım artık tamamen Kobe'nindi.")
a("Peki Kobe, tek başına bir takımı taşıyabilir miydi?",
  dict(k='walk', head='TEK BAŞINA', big='YETER Mİ?', size=150, player=K8b))

# ---------- ch4
a("Dördüncü bölüm: Seksen bir sayılık gece.",
  dict(k='chapter', n=4, title='81 SAYILIK<br>GECE', player=K8b, pose='follow'))
a("İlk cevap kötüydü. Shaq olmadan geçen ilk sezonda Lakers pleyofa bile kalamadı.",
  dict(k='bench', head='2004-05 LAKERS', big='PLEYOF<br>YOK', size=150, player=K8b))
a("Ertesi sezon Phil Jackson geri döndü ve Kobe saldırıya geçti.",
  dr(K8b, G('GEN', 'light'), head='2005-06', big='SALDIRI', size=160))
a("Aralık ayında Dallas'a karşı ilk üç çeyrekte 62 sayı attı.",
  sh(K8b, G('DAL', 'light'), head='ARALIK 2005 · DALLAS', big='3 ÇEYREKTE<br>62 SAYI', size=110))
a("Üç çeyrek bittiğinde Dallas'ın bütün takımı 61 sayıdaydı. Yani Kobe tek başına rakip takımdan fazla atmıştı ve dördüncü çeyrekte hiç oynamadı.",
  dict(k='bars', head='DALLAS · İLK 3 ÇEYREK', items=[dict(v=62, l='KOBE BRYANT', hl=1), dict(v=61, l='TÜM MAVERICKS')]))
a("Ve sonra Toronto maçı geldi. Devre arasında Raptors 63-49 öndeydi.",
  dict(k='duel', head='22 OCAK 2006 · DEVRE ARASI', big='RAPTORS<br>63-49', size=120, a=K8b, b=G('TOR', 'medium', num='15')),
  "Ve sonra Toronto maçı geldi. Devre arasında Raptors 63-49 öndeydi.")
a("Kobe'nin ilk yarıda 26 sayısı vardı. Üçüncü çeyrekte fark on sekize çıktı.",
  dict(k='stats', head='İLK YARI', items=[dict(v='26', l='Kobe sayı'), dict(v='-18', l='en büyük fark')], art='ball'),
  "Kobe'nin ilk yarıda 26 sayısı vardı. Üçüncü çeyrekte fark 18'e çıktı.")
a("Sonra her hücum aynı şekilde bitti: top Kobe'de, şut Kobe'den.",
  sh(K8b, G('TOR', 'dark'), head='3. ÇEYREK', big='HER HÜCUM<br>KOBE', size=110))
a("Üçüncü çeyrekte 27, dördüncü çeyrekte 28 sayı attı. İkinci yarıda tek başına 55 sayı.",
  dict(k='bars', head='İKİNCİ YARI', items=[dict(v=55, l='KOBE BRYANT', hl=1), dict(v=41, l='TÜM RAPTORS')]),
  "Üçüncü çeyrekte 27, dördüncü çeyrekte 28 sayı attı. İkinci yarıda tek başına 55 sayı.")
a("Aynı yarıda bütün Raptors takımı 41 sayıda kaldı.",
  dict(k='duel', head='İKİNCİ YARI', big='55 – 41', size=150, a=K8b, b=G('TOR', 'medium')))
a("Maç 122-104 bitti. Kobe 46 şut denedi ve 28'ini soktu. Serbest atışta 20'de 18 yaptı.",
  dict(k='stats', head='22 OCAK 2006 · 122-104', items=[dict(v='81', l='sayı'), dict(v='28/46', l='saha içi'), dict(v='18/20', l='serbest atış')], art='ball'))
a("Bu, Wilt Chamberlain'in 100 sayısından sonra tarihin en yüksek skoruydu.",
  dict(k='bars', head='O GÜN · TEK MAÇTA EN ÇOK SAYI', items=[dict(v=100, l='CHAMBERLAIN'), dict(v=81, l='BRYANT', hl=1), dict(v=78, l='CHAMBERLAIN'), dict(v=73, l='THOMPSON')]))
a("Kobe o sezonu maç başına 35,4 sayıyla sayı kralı olarak bitirdi. Bir sonraki sezon 31,4 ile yine zirvedeydi.",
  dict(k='bars', head='SAYI KRALLIĞI · SAYI / MAÇ', dec=1, items=[dict(v=35.4, l='2005-06', hl=1), dict(v=31.4, l='2006-07', hl=1), dict(v=25.0, l='KARİYER ORT.')]))
a("Sonraki sezon formasını değiştirdi. Sekiz numara gitti, yirmi dört geldi.",
  dict(k='walk', head='2006 · YENİ NUMARA', big='8 → 24', size=170, player=K24),
  "Sonraki sezon formasını değiştirdi. 8 numara gitti, 24 geldi.")
a("Ama sayılar yetmiyordu. Kobe'nin aklında hâlâ tek bir şey vardı: yüzük.",
  dict(k='trophies', head='HEDEF', items=TR, on=3))

# ---------- ch5
a("Beşinci bölüm: MVP, yenilgi ve rövanş.",
  dict(k='chapter', n=5, title='MVP, YENİLGİ<br>VE RÖVANŞ', player=K24, pose='dribA'))
a("Şubat iki bin sekizde Lakers, Pau Gasol'u takımına kattı.",
  dict(k='roster', head='ŞUBAT 2008', items=[dict(GAS, name='GASOL', role='yeni'), dict(K24, name='BRYANT')]),
  "Şubat 2008'de Lakers, Pau Gasol'u takımına kattı.")
a("Aynı sezon Kobe, kariyerinin tek normal sezon MVP ödülünü kazandı.",
  dict(k='big', head='2007-08', big='MVP', size=200, sub='kariyerinin tek normal sezon MVP ödülü', art='trophy'))
a("Ama finalde rakip Boston Celtics'ti ve şampiyonluğu Boston kazandı.",
  dict(k='bench', head='2008 NBA FİNALİ', big='BOSTON<br>KAZANDI', player=K24))
a("Kobe bir yıl sonra yine finaldeydi. Bu kez rakip Orlando Magic oldu.",
  dict(k='duel', head='2009 NBA FİNALİ', big='LAKERS –<br>MAGIC', a=K24, b=G('ORL', 'dark', num='12', surname='HOWARD')))
a("Lakers kazandı ve Kobe ilk kez finallerin en değerli oyuncusu seçildi.",
  dict(k='cheer', trophy=1, head='2009 · FINALS MVP', big='4. YÜZÜK', size=170, players=[K24]))
a("Ama Shaq olmadan kazandığı bu ilk yüzük bile Boston'ı unutturmadı.",
  dict(k='duel', head='2010', big='YİNE<br>BOSTON', size=150, a=K24, b=G('BOS', 'medium', num='34')))
a("İki bin on finalinde iki takım yine karşılaştı ve seri yedinci maça gitti.",
  dict(k='big', head='2010 NBA FİNALİ', big='7. MAÇ', size=200, art=dict(k='calendar', m='HAZİRAN', d='17', y='2010')),
  "2010 finalinde iki takım yine karşılaştı ve seri yedinci maça gitti.")
a("Kobe o gece kötü şut atıyordu. 24 şutun sadece 6'sı girdi.",
  sh(K24, G('BOS', 'light'), miss=True, head='7. MAÇ', big='6/24', size=170))
a("Lakers bir ara 13 sayı gerideydi. Ama Kobe ribaunt aldı, savunma yaptı, serbest atışları soktu.",
  dr(K24, G('BOS', 'medium'), head='13 SAYI GERİDEN', big='VAZGEÇMEDİ', size=130))
a("Lakers maçı 83-79 kazandı. Kobe 23 sayıyla oynadı ve yine finallerin MVP'si oldu.",
  dict(k='cheer', trophy=1, head='2010 · FINALS MVP', big='83-79', size=190, players=[GAS, K24]))
a("Bu yıllarda ABD milli takımıyla da iki olimpiyat altını kazandı: iki bin sekizde Pekin'de, iki bin on ikide Londra'da.",
  dict(k='cheer', head='2008 PEKİN · 2012 LONDRA', big='2 ALTIN', size=170, players=[dict(team=['#0A3161', '#FFFFFF'], num='10', surname='BRYANT', skin='dark', bald=True)]),
  "Bu yıllarda ABD milli takımıyla da iki olimpiyat altını kazandı: 2008'de Pekin'de, 2012'de Londra'da.")
a("Bu, beşinci ve son şampiyonluğuydu.",
  dict(k='trophies', ring=True, head='5 ŞAMPİYONLUK', items=TR, on=5))
a("Ama kariyerin en zor anı henüz gelmemişti.",
  dict(k='walk', head='SIRADAKİ', big='EN ZOR AN', size=150, player=K24))

# ---------- ch6
a("Altıncı bölüm: Aşil ve veda.",
  dict(k='chapter', n=6, title='AŞİL<br>VE VEDA', player=K24, pose='stand'))
a("On iki Nisan iki bin on üç. Golden State Warriors maçında Kobe yere düştü.",
  dict(k='bench', head='12 NİSAN 2013', big='YERDE', size=170, player=K24),
  "12 Nisan 2013. Golden State Warriors maçında Kobe yere düştü.")
a("O sırada otuz dört yaşındaydı ve Lakers'ı pleyofa taşımak için sezonun son haftalarında neredeyse hiç dinlenmeden oynuyordu.",
  dr(K24, G('GSW', 'medium'), head='NİSAN 2013 · 34 YAŞINDA', big='DİNLENMEK<br>YOK', size=120),
  "O sırada 34 yaşındaydı ve Lakers'ı pleyofa taşımak için sezonun son haftalarında neredeyse hiç dinlenmeden oynuyordu.")
a("Aşil tendonu kopmuştu. Yine de kalktı ve iki serbest atışı da soktu.",
  sh(K24, head='AŞİL TENDONU KOPUK', big='2/2', size=190, sub='serbest atış'))
a("Sonra soyunma odasına kendi ayağıyla yürüyerek gitti.",
  dict(k='walk', away=True, head='O AN', big='KENDİ<br>AYAĞIYLA', player=K24))
a("Geri döndü, ama vücudu artık eskisi gibi değildi.",
  dict(k='bench', head='2013-2015', big='SAKATLIKLAR', size=150, player=K24))
a("Kasım iki bin on beşte, Dear Basketball adlı bir şiirle emekliliğini açıkladı.",
  dict(k='big', head='29 KASIM 2015', big='"DEAR<br>BASKETBALL"', size=120, sub='Sevgili Basketbol', art='mic'),
  "29 Kasım 2015'te, \"Dear Basketball\" adlı bir şiirle emekliliğini açıkladı.")
a("Son maçı on üç Nisan iki bin on altıda, yine Utah Jazz'a karşıydı.",
  dict(k='duel', head='13 NİSAN 2016 · SON MAÇ', big='LAKERS –<br>JAZZ', a=K24, b=G('UTA', 'light')),
  "Son maçı 13 Nisan 2016'da, yine Utah Jazz'a karşıydı.")
a("On dokuz yıl önce dört kötü şut attığı takıma karşı, 50 şut denedi.",
  sh(K24, G('UTA', 'dark'), head='50 ŞUT', big='SON KEZ', size=150),
  "19 yıl önce dört kötü şut attığı takıma karşı, 50 şut denedi.")
a("Dördüncü çeyrekte tek başına 23 sayı attı. Son dakikadaki şutuyla Lakers 97-96 öne geçti.",
  sh(K24, G('UTA', 'light'), head='SON DAKİKA', big='ÖNE GEÇTİ', size=140,
     board=dict(a='LAL', b='UTA', sa=[95, 97], sb=96, per='4. ÇEYREK', at=2.6)))
a("Maç 101-96 bitti. Kobe, otuz yedi yaşında son maçında 60 sayı attı.",
  dict(k='cheer', head='101-96 · VEDA', big='60 SAYI', size=180, players=[K24]),
  "Maç 101-96 bitti. Kobe, 37 yaşında son maçında 60 sayı attı.")
a("Yirmi sezon, tek takım. Bütün kariyeri Lakers'ta geçti.",
  dict(k='stats', head='KARİYER', items=[dict(v='20', l='sezon'), dict(v='1', l='takım')], art=dict(k='jersey', team='LAL', name='BRYANT', num='24')),
  "20 sezon, tek takım. Bütün kariyeri Lakers'ta geçti.")

# ---------- ch7
a("Yedinci bölüm: Miras.",
  dict(k='chapter', n=7, title='MİRAS', player=K24, pose='cheer'))
a("Kobe kariyerini 33.643 sayıyla bitirdi. Emekli olduğunda bu, tarihin üçüncü en yüksek toplamıydı.",
  dict(k='stats', head='KARİYER · 1996-2016', items=[dict(v='33.643', l='sayı'), dict(v='3.', l='o gün tüm zamanlar')], art='ball'))
a("Lakers tarihinin en çok sayı atan oyuncusu da hâlâ o.",
  dict(k='big', head='LAKERS TARİHİ', big='1 NUMARA', size=170, sub='kulübün en çok sayı atan oyuncusu', art=dict(k='jersey', team='LAL', name='BRYANT', num='24')))
a("Beş şampiyonluk, iki Finals MVP, bir normal sezon MVP ödülü ve 18 All-Star seçimi.",
  dict(k='trophies', ring=True, head='5 YÜZÜK · 2 FINALS MVP · 1 MVP · 18 ALL-STAR', items=TR, on=5))
a("All-Star maçında da tam dört kez en değerli oyuncu seçildi.",
  dict(k='timeline', head='ALL-STAR MVP', items=[dict(y='2002', t='MVP'), dict(y='2007', t='MVP'), dict(y='2009', t='MVP'), dict(y='2011', t='MVP')]),
  "All-Star maçında da tam dört kez en değerli oyuncu seçildi (2002, 2007, 2009, 2011).")
a("Lakers, iki bin on yedide hem sekiz hem yirmi dört numaralı formasını emekli etti.",
  dict(k='roster', head='18 ARALIK 2017', items=[dict(K8, name='8', role='1996-2006'), dict(K24, name='24', role='2006-2016')]),
  "Lakers, 18 Aralık 2017'de hem 8 hem 24 numaralı formasını emekli etti.")
a("Aynı takımda iki forma numarası emekli edilen tek oyuncu o.",
  dict(k='big', head='TEK OYUNCU', big='8 + 24', size=200, sub='aynı takımda iki numara emekli', art=dict(k='jersey', team='LAL', name='BRYANT', num='24')))
a("Dear Basketball şiirinden yapılan kısa film, iki bin on sekizde Oscar kazandı.",
  dict(k='big', head='2018', big='OSCAR', size=200, sub='en iyi animasyon kısa film', art='star'),
  "\"Dear Basketball\" şiirinden yapılan kısa film, 2018'de Oscar kazandı.")
a("Kobe Bryant, Ocak iki bin yirmide bir helikopter kazasında hayatını kaybetti.",
  dict(k='walk', away=True, head='OCAK 2020', big='VEDA', size=170, player=K24),
  "Kobe Bryant, Ocak 2020'de bir helikopter kazasında hayatını kaybetti.")
a("Aynı yıl Basketbol Onur Listesi'ne, yani Hall of Fame'e seçildi.",
  dict(k='big', head='2020', big='HALL OF FAME', size=130, sub='Basketbol Onur Listesi', art='star'))
a("Seksen bir sayılık rekoru ise yirmi yıl ikinci sırada kaldı.",
  dict(k='bars', head='TEK MAÇTA EN ÇOK SAYI · 2026', items=[dict(v=100, l='CHAMBERLAIN'), dict(v=83, l='ADEBAYO'), dict(v=81, l='BRYANT', hl=1), dict(v=78, l='CHAMBERLAIN')]),
  "81 sayılık skoru ise 20 yıl ikinci sırada kaldı.")
a("Ancak Mart iki bin yirmi altıda Bam Adebayo 83 sayı atarak onu geçebildi.",
  dict(k='big', head='10 MART 2026', big='83', size=220, sub='Bam Adebayo · Miami Heat', art=dict(k='medal', t='83', c='#98002E')),
  "Ancak 10 Mart 2026'da Bam Adebayo 83 sayı atarak onu geçebildi.")
a("Ama Kobe'den kalan asıl şey bir sayı değil, bir çalışma şekli.",
  dict(k='big', head='ASIL MİRAS', big='ZİHNİYET', size=170, art='ring'))
a("Dört kötü şuttan sonra saklanmamak. Bir dahaki şutu istemek.",
  dict(k='bullets', head='MAMBA ZİHNİYETİ', items=['Hatadan saklanma', 'Bir sonraki şutu iste', 'Her gün çalış'], art='ball'))
a("Bugün bir genç oyuncu kritik anda topu istediğinde, birçok kişi hâlâ onun adını anıyor.",
  dr(K24, G('GEN', 'medium'), head='BUGÜN BİLE', big='KOBE<br>ANI'))
a("Sence Kobe'nin en büyük anı hangisi: 81 sayılık gece mi, iki bin on finalinin yedinci maçı mı, yoksa 60 sayılık veda mı? Yorumlara yaz.",
  dict(k='bullets', head='SENCE HANGİSİ?', items=['2006: 81 sayı', '2010: 7. maç', '2016: 60 sayılık veda'], art='q'),
  "Sence Kobe'nin en büyük anı hangisi: 81 sayılık gece mi, 2010 finalinin yedinci maçı mı, yoksa 60 sayılık veda mı? Yorumlara yaz.")
a("Efsaneler serisinin sonraki bölümleri için kanala abone ol.",
  dr(K24, head='nba1o1', big='ABONE OL', size=150, sub='Efsaneler serisi devam ediyor'))

D = dict(channel='nba', title="Kobe Bryant: 81 Sayı ve Mamba Zihniyeti", intro_chapter='Giriş', right='EFSANELER',
         squeeze=0.16, tempo=1.06, gap=[0.04, 0.12], engine=2, seed=2,
         thumb=dict(kicker='KOBE BRYANT', title='18 GERİDE<br>81 SAYI', sub='TEK GECEDE', player=K8b, pose='shoot', y=760, s=1.95),
         sources=[
 "https://www.nba.com/news/kobe-bryant-81-point-game-20th-anniversary",
 "https://www.wral.com/kobe-bryant-fast-facts/16855938/",
 "https://www.foxsports.com/articles/nba/ap-was-there-kobe-bryant-scores-81-points",
 "https://global.espn.com/nba/story/_/id/15202045/kobe-bryant-final-game-flurry-jump-shots-glory",
 "https://www.nba.com/lakers/tdikh/1220",
 "https://news.yahoo.com/date-lakers-trade-pau-gasol-042814851.html",
 "https://www.espn.com/blog/statsinfo/post/_/id/113928/by-the-numbers-10-year-anniversary-of-kobe-bryants-81-point-game",
 "https://www.nba.com/news/kobe-bryant-10-things-to-know",
 "https://www.fox5ny.com/news/timeline-a-look-at-the-legendary-career-of-kobe-bryant",
 "https://www.npr.org/sections/thetwo-way/2016/04/13/474107238/kobe-bryants-life-and-career-by-the-numbers",
 "https://www.cbssports.com/nba/news/lakers-kobe-bryant-scores-60-points-makes-nba-history-in-final-game",
 "https://www.cbsnews.com/news/lakers-beat-celtics-for-championship-83-79/",
 "https://www.nbcnewyork.com/news/lakers-storm-back-from-13-down-to-win-nba-ttitle/1890455/",
 "https://www.si.com/nba/lakers/news/lakers-how-four-air-balls-helped-make-kobe-bryant-a-playoff-legend-ee21",
 "https://www.nbclosangeles.com/news/sports/Kobe-Bryant-reflects-on-air-balls-against-Utah-Jazz-365539921.html",
 "https://www.nba.com/lakers/tdikh/0412",
 "https://www.espn.com/blog/los-angeles/lakers/post/_/id/36428/dont-forget-bryants-free-throws",
 "https://www.nba.com/news/legendary-moments-shaquille-oneal-trade-lakers-heat",
 "https://www.nba.com/news/history-top-moments-lakers-complete-5th-three-peat-in-nba-history",
 "https://wtop.com/washington-wizards/2026/03/most-points-game/",
 "https://www.npr.org/2026/03/11/g-s1-113255/bam-heats-adebayo-scores-83-points-2nd-only-to-wilt-chamberlain-in-nba-history",
 "https://www.nbcnews.com/news/sports/kobe-bryant-posthumously-elected-basketball-hall-fame-n1176761",
 "https://www.cbsnews.com/amp/news/naismith-memorial-basketball-hall-of-fame-kobe-bryant-tim-duncan-kevin-garnett-today-2020-04-04"],
         segments=S)
json.dump(D, open(os.path.join(H, 'script.json'), 'w'), ensure_ascii=False, indent=1)
print(len(S), 'segments', sum(len(s['say'].split()) for s in S), 'words')
