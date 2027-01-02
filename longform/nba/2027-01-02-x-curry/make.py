import json
P='/home/claude/packet-secrets/longform/nba/2027-01-02-x-curry/'
C=dict(team='GSW',num='30',surname='CURRY',skin='medium',hair='#1c130d',name='CURRY')
CD=dict(C,team=['#C8102E','#111111'],num='30')          # Davidson, #30
CU=dict(C,team='USA',num='4')                             # Team USA 2024, #4
DELL=dict(team='CHA',num='30',surname='CURRY',skin='medium',bald=True,name='DELL CURRY')
OKC=dict(team='OKC',skin='dark');CLE=dict(team='CLE',skin='dark');BOS=dict(team='BOS',skin='light');NYK=dict(team='NYK',skin='dark')
KU=dict(team=['#0051BA','#E8000D'],skin='dark');GONZ=dict(team=['#002967','#C8102E'],skin='light');WIS=dict(team=['#C5050C','#FFFFFF'],skin='light')
SRB=dict(team=['#C6363C','#FFFFFF'],skin='light');FRA=dict(team=['#1B3C8C','#FFFFFF'],skin='dark')
KYRIE=dict(team='CLE',num='2',surname='IRVING',skin='medium')
IGGY=dict(team='GSW',num='9',surname='IGUODALA',skin='dark',name='IGUODALA')
KLAY=dict(team='GSW',num='11',surname='THOMPSON',skin='medium',name='THOMPSON')
DRAY=dict(team='GSW',num='23',surname='GREEN',skin='dark',name='GREEN')
def sh(p,d=None,**k): return dict(k='shot',player=p,**({'def':d} if d else {}),**k)
def dr(p,d=None,**k): return dict(k='dribble',player=p,**({'def':d} if d else {}),**k)
G=[
("Yirmi yedi Şubat iki bin on altı, Oklahoma City. Uzatmanın son saniyeleri, skor 118 eşit. Curry topu alıyor, orta çizginin birkaç adım ötesinden şutu bırakıyor.",
 sh(C,OKC,head='27 ŞUBAT 2016 · OKLAHOMA CITY',big='SON<br>SANİYE',size=150,board=dict(a='GSW',b='OKC',sa=118,sb=118,per='UZATMA')),"27 Şubat 2016, Oklahoma City. Uzatmanın son saniyeleri, skor 118 eşit. Curry topu alıyor, orta çizginin birkaç adım ötesinden şutu bırakıyor."),
("Top fileyi buluyor. 121-118. O gece 46 sayı ve on iki üçlük. Ama bu hikâye, kimsenin ona inanmadığı yerden başlıyor.",
 sh(C,OKC,head='UZATMA · SON SANİYE',big='121-118',size=170,board=dict(a='GSW',b='OKC',sa=[118,121],sb=118,per='MAÇ SONU')),"Top fileyi buluyor. 121-118. O gece 46 sayı ve 12 üçlük. Ama bu hikâye, kimsenin ona inanmadığı yerden başlıyor."),
("Bu oyuncuyu büyük üniversiteler istememişti. NBA'deki ilk yıllarında ise ayak bilekleri kariyerini tehdit ediyordu.",
 dict(k='bench',head='ÖNCESİ',big='KİMSE<br>İNANMADI',size=140,player=CD)),
("Peki çelimsiz bir şutör, nasıl dört şampiyonluk kazandı ve basketbolun oynanış şeklini değiştirdi?",
 dict(k='title',kicker='nba1o1 · EFSANELER',title='STEPHEN<br>CURRY',sub='basketbolu değiştiren şutör',player=C,pose='shoot')),
# 1
("Birinci bölüm: Küçük okulun büyük şutörü.", dict(k='chapter',n=1,title='KÜÇÜK OKULUN<br>BÜYÜK ŞUTÖRÜ',player=CD,pose='shoot')),
("Stephen Curry, on dört Mart bin dokuz yüz seksen sekizde Ohio'nun Akron şehrinde doğdu. Babası Dell Curry, NBA'de on altı sezon oynamış bir şutördü. Stephen, basketbolu onun maçlarını izleyerek ve onunla çalışarak öğrendi.",
 dict(k='roster',head='14 MART 1988 · AKRON',items=[dict(DELL,role='baba · 16 sezon NBA'),dict(CD,name='STEPHEN',role='oğul')]),"Stephen Curry, 14 Mart 1988'de Ohio'nun Akron şehrinde doğdu. Babası Dell Curry, NBA'de 16 sezon oynamış bir şutördü. Stephen, basketbolu onun maçlarını izleyerek ve onunla çalışarak öğrendi."),
("Lisede parlasa da büyük basketbol okulları onunla pek ilgilenmedi. O da evine yakın, küçük bir okul olan Davidson'a gitti.",
 dict(k='walk',head='ÜNİVERSİTE',big='DAVIDSON',size=170,sub='büyük okullar istemedi',player=CD)),
("Mart iki bin sekizde, onuncu sıradan turnuvaya giren Davidson, ilk maçta Gonzaga ile karşılaştı. Curry 40 sayı attı, bunların 30'u ikinci yarıdaydı.",
 dict(k='bars',head='MART 2008 · GONZAGA',items=[dict(v=10,l='ilk yarı'),dict(v=30,l='ikinci yarı',hl=True)]),"Mart 2008'de, 10. sıradan turnuvaya giren Davidson, ilk maçta Gonzaga ile karşılaştı. Curry 40 sayı attı, bunların 30'u ikinci yarıdaydı."),
("Sonra Georgetown'u, ardından Wisconsin'i de elediler. Biri ikinci, diğeri üçüncü sıradaki büyük okullardı. Wisconsin maçında Curry 33 sayı attı.",
 dr(CD,WIS,head='SON 16 · WISCONSIN',big='73-56',size=170,sub='Curry 33 sayı')),
("Son sekizde rakip, bir numaralı takım Kansas'tı. Davidson iki sayı gerideydi ve son hücum onlarındı.",
 dict(k='duel',head='SON 8 · KANSAS',big='59-57',size=170,sub='top Davidson\'da',a=CD,b=KU)),
("Kansas bütün savunmasını Curry'ye göre kurmuştu, o yine de 25 sayı attı. Son hücumda Curry'ye ikili sıkıştırma geldi. Topu takım arkadaşı Jason Richards'a verdi. Uzaktan atılan son şut panyaya çarptı ve içeri girmedi.",
 sh(dict(team=['#C8102E','#111111'],num='',skin='light'),KU,miss=True,head='SON ŞUT',big='KANSAS<br>59-57',size=140,board=dict(a='DAV',b='KU',sa=57,sb=59,per='MAÇ SONU'))),
("Kansas o yıl şampiyon oldu. Curry ise o dört maçta ortalama 32 sayı atmış ve adını bütün ülkeye duyurmuştu.",
 dict(k='big',head='NCAA TURNUVASI',big='4 MAÇTA<br>32 ORTALAMA',size=130,sub='adı bütün ülkede',art='star')),
("Ertesi sezon maç başına 28,6 sayıyla bütün ülkenin en skorer oyuncusu oldu. Ama NBA, bu çelimsiz guardı gerçekten istiyor muydu?",
 dict(k='bars',head='2008-09 · DAVIDSON',dec=1,items=[dict(v=28.6,l='sayı · ülke lideri',hl=True)]),"Ertesi sezon (2008-09) maç başına 28,6 sayıyla bütün ülkenin en skorer oyuncusu oldu. Ama NBA, bu çelimsiz guardı gerçekten istiyor muydu?"),
# 2
("İkinci bölüm: Yedinci seçim.", dict(k='chapter',n=2,title='YEDİNCİ SEÇİM',player=C,pose='stand')),
("Yirmi beş Haziran iki bin dokuz. Minnesota beşinci ve altıncı sırada iki oyun kurucu seçti: Ricky Rubio ve Jonny Flynn.",
 dict(k='roster',head='2009 DRAFTI · MINNESOTA',items=[dict(team='MIN',skin='light',name='RUBIO',num='',role='5. seçim'),dict(team='MIN',skin='dark',name='FLYNN',num='',role='6. seçim')]),"25 Haziran 2009. Minnesota 5. ve 6. sırada iki oyun kurucu seçti: Ricky Rubio ve Jonny Flynn."),
("Golden State Warriors ise yedinci sırada Stephen Curry'yi aldı. Takımın o günkü genel menajeri Larry Riley, sonradan onu draftın en iyi ikinci oyuncusu olarak gördüğünü anlattı.",
 dict(k='walk',head='25 HAZİRAN 2009 · 7. SEÇİM',big='GOLDEN<br>STATE',size=150,player=C),"Golden State Warriors ise 7. sırada Stephen Curry'yi aldı. Takımın o günkü genel menajeri Larry Riley, sonradan onu draftın en iyi ikinci oyuncusu olarak gördüğünü anlattı."),
("İlk yıllar kolay geçmedi. Sağ ayak bileği iki kez ameliyat edildi. İki bin on bir, on iki sezonunda altmış altı maçın sadece yirmi altısında oynayabildi.",
 dict(k='bars',head='2011-12 · 66 MAÇLIK SEZON',items=[dict(v=26,l='oynadı',hl=True),dict(v=40,l='kaçırdı')]),"İlk yıllar kolay geçmedi. Sağ ayak bileği iki kez ameliyat edildi. 2011-12 sezonunda 66 maçın sadece 26'sında oynayabildi."),
("Otuz bir Ekim iki bin on ikide Warriors yine de riski aldı: dört yıllık, kırk dört milyon dolarlık bir sözleşme uzatması.",
 dict(k='big',head='31 EKİM 2012',big='4 YIL<br>44 MİLYON',size=140,sub='sakat bir oyuncuya mı?',art=dict(k='calendar',m='EKİM',d='31',y='2012')),"31 Ekim 2012'de Warriors yine de riski aldı: 4 yıllık, 44 milyon dolarlık bir sözleşme uzatması."),
("Ayak bileği o sezon dayandı. Curry 272 üçlük attı ve Ray Allen'ın iki bin beş, altı sezonundan kalan 269'luk rekorunu geçti.",
 dict(k='bars',head='BİR SEZONDA EN ÇOK ÜÇLÜK',items=[dict(v=269,l='ALLEN · 2005-06'),dict(v=272,l='CURRY · 2012-13',hl=True)]),"Ayak bileği o sezon dayandı. Curry 272 üçlük attı ve Ray Allen'ın 2005-06 sezonundan kalan 269'luk rekorunu geçti."),
("Bu rekor bir başlangıçtı. Peki sadece iyi bir şutör olarak mı kalacaktı, yoksa takımını zirveye taşıyabilecek miydi?",
 sh(C,GEN:=dict(team='GEN',skin='light'),head='2013',big='SADECE<br>ŞUTÖR MÜ?',size=140)),
# 3
("Üçüncü bölüm: Kırk yıllık bekleyiş.", dict(k='chapter',n=3,title='KIRK YILLIK<br>BEKLEYİŞ',art='trophy')),
("İki bin on dört, on beş sezonunda Warriors altmış yedi maç kazandı. Curry de sezonun en değerli oyuncusu seçildi.",
 dict(k='big',head='2014-15 · 67-15',big='MVP',size=220,sub='ilk MVP ödülü',art=dict(k='medal',t='MVP',c='#FFC72C')),"2014-15 sezonunda Warriors 67 maç kazandı. Curry de sezonun en değerli oyuncusu seçildi."),
("Finalde rakip, LeBron James'in takımı Cleveland'dı. Altıncı maçı Warriors, 105'e 97 kazandı.",
 dr(C,CLE,head='2015 FİNALİ · 6. MAÇ',big='105-97',size=170,board=dict(a='GSW',b='CLE',sa=[97,105],sb=97,per='MAÇ SONU')),"Finalde rakip, LeBron James'in takımı Cleveland'dı. 6. maçı Warriors, Cleveland'da 105-97 kazandı."),
("Curry o gece 25 sayı ve 8 asistle oynadı. Warriors seriyi 4-2 aldı ve bin dokuz yüz yetmiş beşten beri ilk kez şampiyon oldu.",
 dict(k='cheer',trophy=1,head='2015 NBA ŞAMPİYONU',big='40 YIL<br>SONRA',size=140,players=[KLAY,C,DRAY]),"Curry o gece 25 sayı ve 8 asistle oynadı. Warriors seriyi 4-2 aldı ve 1975'ten beri ilk kez şampiyon oldu."),
("Ama finalin en değerli oyuncusu ödülü Andre Iguodala'ya gitti. Curry'nin koleksiyonunda bir eksik kalmıştı.",
 dict(k='trophies',head='CURRY · 2015',items=[dict(y='MVP',t='✓'),dict(y='YÜZÜK',t='✓'),dict(y='FİNAL MVP',t='?')],on=2)),
# 4
("Dördüncü bölüm: Yetmiş üç galibiyet.", dict(k='chapter',n=4,title='YETMİŞ ÜÇ<br>GALİBİYET',player=C,pose='follow')),
("Ertesi sezon Curry bambaşka bir seviyeye çıktı. Oklahoma'daki o maçta attığı on iki üçlük, tek maç rekoruna eşitti. O gecenin sonunda sezon toplamı 288 olmuştu. Yani kendi rekorunu daha şubatta geçmişti.",
 dict(k='big',head='TEK MAÇTA ÜÇLÜK',big='12',size=240,sub='NBA rekoruna eşit',art=dict(k='jersey',team='GSW',name='CURRY',num='30')),"Oklahoma'daki 12 üçlük, tek maç rekoruna eşitti. Sezon toplamı 288: kendi rekorunu daha şubatta geçti."),
("Sezonu 402 üçlükle bitirdi. Bir önceki rekor da onundu: 286.",
 dict(k='bars',head='BİR SEZONDA EN ÇOK ÜÇLÜK',items=[dict(v=272,l='2012-13'),dict(v=286,l='2014-15'),dict(v=402,l='2015-16',hl=True)])),
("Sahadan yüzde 50,4, üçlükte yüzde 45,4, serbest atışta yüzde 90,8 isabetle oynadı. Maç başına 30,1 sayıyla ligin en skorer oyuncusuydu. Warriors ise sezonu yetmiş üç galibiyet, dokuz yenilgiyle bitirdi ve doksan altı Bulls'un rekorunu geçti.",
 dict(k='bars',head='EN İYİ NORMAL SEZON',items=[dict(v=72,l='BULLS · 1995-96'),dict(v=73,l='WARRIORS · 2015-16',hl=True)]),"Sahadan yüzde 50,4, üçlükte yüzde 45,4, serbest atışta yüzde 90,8 isabetle oynadı. Maç başına 30,1 sayıyla ligin en skorer oyuncusuydu. Warriors ise sezonu 73-9 bitirdi ve 96 Bulls'un rekorunu geçti."),
("Ve MVP oylamasında 131 oylamacının hepsi onu birinci sıraya yazdı. NBA tarihinde ilk kez biri bu ödülü oybirliğiyle kazanıyordu. Üstelik bu, üst üste ikinci MVP ödülüydü.",
 dict(k='big',head='MAYIS 2016 · MVP',big='131 / 131',size=170,sub='ilk oybirliğiyle MVP',art=dict(k='medal',t='MVP',c='#FFC72C'))),
("Finalde yine Cleveland vardı. Warriors seride 3-1 öne geçti. Şampiyonluğa tek galibiyet kalmıştı.",
 dict(k='trophies',head='2016 FİNALİ',items=[dict(y='1. MAÇ',t='G'),dict(y='2. MAÇ',t='G'),dict(y='3. MAÇ',t='M'),dict(y='4. MAÇ',t='G')],on=4)),
("Ama sonraki üç maçı kaybettiler. Yedinci maçın sonunda, elli üç saniye kala üçlüğü Kyrie Irving attı. Cleveland 93-89 kazandı.",
 sh(KYRIE,dict(C,flip=True),head='7. MAÇ · 53 SANİYE KALA',big='93-89',size=170,board=dict(a='CLE',b='GSW',sa=[89,93],sb=89,per='MAÇ SONU')),"Ama sonraki üç maçı kaybettiler. 7. maçta, 53 saniye kala Kyrie Irving, Curry'nin üzerinden üçlüğü attı. Cleveland 93-89 kazandı."),
("Warriors, finalde 3-1 öndeyken kupayı kaybeden ilk takım oldu. En iyi sezonun sonu, en acı gece olmuştu. Peki bu yenilgiden sonra Curry neyi kanıtlamak zorundaydı?",
 dict(k='walk',away=True,head='19 HAZİRAN 2016',big='3-1<br>ÖNDEYDİLER',size=130,player=C)),
# 5
("Beşinci bölüm: Eksik ödül.", dict(k='chapter',n=5,title='EKSİK<br>ÖDÜL',art=dict(k='medal',t='FİNAL MVP',c='#FFC72C'))),
("Warriors bu acıdan sonra iki bin on yedi ve iki bin on sekizde iki şampiyonluk daha kazandı. Ama finalin en değerli oyuncusu ödülü yine Curry'ye gitmedi.",
 dict(k='trophies',head='CURRY · YÜZÜKLER',items=[dict(y='2015'),dict(y='2017'),dict(y='2018'),dict(y='?')],on=3),"Warriors bu acıdan sonra 2017 ve 2018'de iki şampiyonluk daha kazandı. Ama finalin en değerli oyuncusu ödülü yine Curry'ye gitmedi."),
("İki bin yirmi iki finalinde rakip Boston Celtics'ti. Boston'daki dördüncü maçta Warriors seride 2-1 gerideydi.",
 dict(k='duel',head='2022 FİNALİ · BOSTON',big='1-2<br>GERİDE',size=140,a=C,b=BOS),"2022 finalinde rakip Boston Celtics'ti. Boston'daki 4. maçta Warriors seride 2-1 gerideydi."),
("Curry o gece 43 sayı attı ve seriyi eşitledi. NBA'in kendi sitesi bunu, belki de kariyerinin en önemli performansı diye yazdı.",
 dr(C,BOS,head='2022 FİNALİ · 4. MAÇ',big='43 SAYI',size=170,sub='seri 2-2')),
("Altıncı maç da Boston'daydı. Warriors o maçı da kazandı ve sekiz yılda dördüncü şampiyonluğunu aldı.",
 dict(k='cheer',trophy=1,head='2022 NBA ŞAMPİYONU',big='4. YÜZÜK',size=150,players=[DRAY,C,KLAY]),"6. maç da Boston'daydı. Warriors o maçı da kazandı ve 8 yılda 4. şampiyonluğunu aldı."),
("Curry finali maç başına 31 sayı, 6 ribaunt ve 5 asistle bitirdi. Bu kez finalin en değerli oyuncusu ödülü oybirliğiyle onundu. Peki otuz dört yaşındaki bu şutör, rekorlarda daha nereye kadar gidebilirdi?",
 dict(k='stats',head='FİNAL MVP · 2022',items=[dict(v='31',l='sayı ortalaması'),dict(v='OYBİRLİĞİ',l='final MVP oylaması')],art=dict(k='medal',t='FİNAL MVP',c='#FFC72C')),"Finalde maç başına 31 sayı, 6 ribaunt, 5 asist. Final MVP oybirliğiyle onun. Peki 34 yaşındaki bu şutör daha nereye kadar gidebilirdi?"),
# 6
("Altıncı bölüm: Üçlüklerin kralı.", dict(k='chapter',n=6,title='ÜÇLÜKLERİN<br>KRALI',player=C,pose='follow')),
("Aralık iki bin yirmi bir, New York, Madison Square Garden. Curry maçın ilk çeyreğinde kariyerinin 2.974. üçlüğünü atıyor. Basketbolun en ünlü salonlarından birinde, bir rekor el değiştiriyor.",
 sh(C,NYK,head='ARALIK 2021 · NEW YORK',big='2.974',size=190,sub='ilk çeyrek'),"Aralık 2021, New York, Madison Square Garden. Curry maçın ilk çeyreğinde kariyerinin 2.974. üçlüğünü atıyor. Basketbolun en ünlü salonlarından birinde, bir rekor el değiştiriyor."),
("Böylece Ray Allen'ın 2.973'lük rekoru geride kalıyor. Allen bu sayıya bin üç yüz maçta ulaşmıştı, Curry ise yedi yüz seksen dokuzuncu maçında geçti.",
 dict(k='bars',head='REKORA KAÇ MAÇTA?',items=[dict(v=1300,l='ALLEN'),dict(v=789,l='CURRY',hl=True)]),"Böylece Ray Allen'ın 2.973'lük rekoru geride kalıyor. Allen bu sayıya 1.300 maçta ulaşmıştı, Curry ise 789. maçında geçti."),
("Mart iki bin yirmi beşte, Sacramento Kings maçında bir sınır daha aştı ve dört bin üçlüğe ulaşan ilk oyuncu oldu.",
 dict(k='big',head='13 MART 2025 · KINGS',big='4.000',size=220,sub='ilk ve tek',art=dict(k='calendar',m='MART',d='13',y='2025')),"Mart 2025'te, Sacramento Kings maçında bir sınır daha aştı ve 4.000 üçlüğe ulaşan ilk oyuncu oldu."),
("O gün ligde üç bin üçlüğü geçen tek diğer oyuncu James Harden'dı. Curry ise onun da çok önündeydi.",
 dict(k='bars',head='KARİYER ÜÇLÜK',items=[dict(v=2973,l='ALLEN · eski rekor'),dict(v=4000,l='CURRY · MART 2025',hl=True)]),"O gün ligde 3.000 üçlüğü geçen tek diğer oyuncu James Harden'dı. Curry ise onun da çok önündeydi."),
("Bugün mahalle sahalarında çocuklar çizginin çok gerisinden şut deniyor. Takımlar da hücumlarını üçlük üzerine kuruyor. Bunun baş sebeplerinden biri Curry. Ama koleksiyonunda hâlâ bir eksik vardı: bir olimpiyat altını.",
 dict(k='dribble',head='YENİ BASKETBOL',big='ÇİZGİNİN<br>GERİSİNDEN',size=130,player=dict(team='GEN',skin='medium',num='30'),bg='street')),
# 7
("Yedinci bölüm: Paris'te altın.", dict(k='chapter',n=7,title="PARİS'TE<br>ALTIN",player=CU,pose='cheer')),
("Yaz iki bin yirmi dört. Curry ilk kez olimpiyatlarda, dört numaralı formayla oynuyor. Yarı finalde Sırbistan, Amerika'yı on yedi sayı geride bırakıyor.",
 dict(k='duel',head='PARİS 2024 · YARI FİNAL',big='-17',size=200,sub='Sırbistan önde',a=CU,b=SRB),"Yaz 2024. Curry ilk kez olimpiyatlarda, 4 numaralı formayla oynuyor. Yarı finalde Sırbistan, Amerika'yı 17 sayı geride bırakıyor."),
("Curry on dört üçlük denemesinin dokuzunu sokuyor ve 36 sayı atıyor. Amerika maçı 95-91 çeviriyor.",
 sh(CU,SRB,head='YARI FİNAL · SIRBİSTAN',big='95-91',size=170,sub='Curry 36 sayı · 9 üçlük',board=dict(a='USA',b='SRB',sa=[91,95],sb=91,per='MAÇ SONU')),"Curry 14 üçlük denemesinin 9'unu sokuyor ve 36 sayı atıyor. Amerika maçı 95-91 çeviriyor."),
("Finalde ev sahibi Fransa, ikinci yarıda farkı defalarca kapatmaya çalışıyor. Salon ayakta.",
 dict(k='duel',head='FİNAL · FRANSA',big='FRANSA<br>YAKLAŞIYOR',size=130,a=CU,b=FRA)),
("Curry son çeyrekte, iki dakikalık bir bölümde dört üçlük atıyor ve farkı yeniden açıyor.",
 sh(CU,FRA,head='FİNAL · 4. ÇEYREK',big='2 DAKİKADA<br>4 ÜÇLÜK',size=130)),
("Amerika 98-87 kazanıyor. Curry 24 sayıyla bitiriyor ve NBA şampiyonluklarının yanına bir de olimpiyat altını ekliyor. Amerika için bu, üst üste beşinci olimpiyat altınıydı.",
 dict(k='cheer',trophy=0,head='PARİS 2024',big='ALTIN',size=200,sub='ABD 98-87 Fransa',players=[CU]),"Amerika 98-87 kazanıyor. Curry 24 sayıyla bitiriyor ve NBA şampiyonluklarının yanına bir de olimpiyat altını ekliyor. Amerika için bu, üst üste beşinci olimpiyat altınıydı."),
# legacy
("Peki Curry'yi bu kadar özel yapan ne? Belki de onu küçümseyen herkesin ölçtüğü şeylerin, onun oyununda önemi olmaması.",
 dict(k='big',head='SORU',big='NEDEN<br>ÖZEL?',size=170,art='q')),
("Büyük okullar istemediği için küçük bir okula gitti. Ayak bilekleri yüzünden ucuz bir sözleşmeye imza attı. Ama ödülleri kazanan yine o oldu. Onu küçümseyenler haklı çıksaydı, bugün basketbol bambaşka oynanıyor olurdu.",
 dict(k='trophies',head='CURRY · KARİYER',items=[dict(y='2 MVP'),dict(y='4 YÜZÜK'),dict(y='FİNAL MVP'),dict(y='ALTIN')],on=4)),
("İki MVP, dört şampiyonluk, finalin en değerli oyuncusu ödülü ve bir olimpiyat altını. Üstelik kariyer üçlük rekoru hâlâ her maçta büyüyor.",
 sh(C,GEN,head='HİKÂYE SÜRÜYOR',big='REKOR<br>BÜYÜYOR',size=140),"2 MVP, 4 şampiyonluk, final MVP ödülü ve bir olimpiyat altını. Üstelik kariyer üçlük rekoru hâlâ her maçta büyüyor."),
("Sizce Curry'nin kariyerindeki en büyük an hangisi: Oklahoma'daki son saniye şutu mu, Boston'daki kırk üç sayı mı, yoksa Paris'teki son dakikalar mı? Yorumlara yaz.",
 dict(k='roster',head='SENCE?',items=[dict(C,name='OKLAHOMA',role='2016'),dict(C,name='BOSTON',role='2022'),dict(CU,name='PARİS',role='2024')])),
("Efsaneler serisinin sonraki bölümleri için kanala abone ol. Bir sonraki efsanede görüşmek üzere.",
 dr(C,head='nba1o1',big='ABONE OL',size=150,sub='Efsaneler serisi devam ediyor')),
]
segs=[]
for g in G:
    s=dict(say=g[0],card=g[1])
    if len(g)>2: s['show']=g[2]
    segs.append(s)
S=dict(channel='nba',title="Stephen Curry: Basketbolu Değiştiren Şutör",intro_chapter='Giriş',right='EFSANELER',squeeze=0.16,tempo=1.06,gap=[0.04,0.12],engine=2,seed=6,
 thumb=dict(kicker='STEPHEN CURRY',title='BÜYÜK<br>OKULLAR<br>İSTEMEDİ',size=160,sub='SONRA 4 YÜZÜK',player=C,pose='shoot',y=650,s=1.7),
 sources=[
 'https://www.slate.com/articles/sports/sports_nut/2016/03/how_stephen_curry_nearly_led_davidson_to_the_2008_final_four.html',
 'https://davidsonwildcats.com/news/2018/3/28/mens-basketball-10-years-ago-wildcats-defeat-three-giants-en-route-to-berth-in-elite-eight',
 'https://davidsonwildcats.com/news/2008/3/30/MBB03302008',
 'https://www.biography.com/athletes/a69708163/stephen-curry',
 'https://www.nba.com/player/201939/steph-curry/bio',
 'https://www.nba.com/news/clock-larry-riley-golden-state-warriors-drafting-stephen-curry-2009',
 'https://www.si.com/nba/2012/10/31/stephen-curry-golden-state-warriors-contract-extension',
 'https://africa.espn.com/nba/story/_/id/8576514/stephen-curry-golden-state-warriors-agrees-four-year-contract-extension',
 'https://www.nba.com/warriors/news/stephen-curry-establishes-new-nba-single-season-three-point-record',
 'https://nbcsports.com/nba/news/stephen-curry-breaks-ray-allens-record-for-most-threes-in-a-season-video',
 'https://www.npr.org/sections/thetwo-way/2015/06/16/415093089/golden-state-warriors-bring-home-first-nba-title-in-40-years',
 'https://thescore.com/nba/news/781620',
 'https://www.nba.com/warriors/news-blogs/warriors-archive-73-win-season-20160227-at-okc',
 'https://www.cbsnews.com/sanfrancisco/news/curry-fires-32-foot-winning-shot-to-beat-oklahoma-warriors-win-121-118-in-ot',
 'https://www.si.com/nba/2016/02/28/stephen-curry-game-winner-thunder-warriors-instant-classic',
 'https://pr.nba.com/stephen-curry-2015-16-kia-nba-mvp-award-warriors',
 'https://www.si.com/nba/2016/05/10/stephen-curry-unanimous-mvp-golden-state-warriors',
 'https://www.cbsnews.com/sanfrancisco/news/warriors-lose-nba-championship-to-cleveland-cavs',
 'https://abc7news.com/post/cavaliers-become-first-team-to-rally-from-3-1-series-deficit-in-nba-finals/1392625/',
 'https://www.nba.com/news/stephen-curry-wins-2022-bill-russell-nba-finals-mvp-award',
 'https://www.cbssports.com/nba/news/2022-nba-finals-stephen-curry-wins-his-first-finals-mvp-award-after-leading-golden-state-to-title',
 'https://www.cbssports.com/nba/news/stephen-curry-breaks-ray-allens-all-time-3-point-record-at-madison-square-garden-in-warriors-win-over-knicks/',
 'https://sports.inquirer.net/444701/stephen-curry-sets-nbas-all-time-3-point-scoring-record',
 'https://www.cbssports.com/nba/news/warriors-stephen-curry-becomes-first-nba-player-to-make-4000-3-pointers-and-5000-is-within-his-reach',
 'https://africa.espn.com/nba/story/_/id/44239619/stephen-curry-golden-state-warriors-4000-3-pointers',
 'https://www.fiba.basketball/en/news/and-finally-steph-erupted-36-points-and-9-threes',
 'https://africa.espn.com/olympics/story/_/id/40783047/us-stuns-serbia-4th-quarter-rally-one-win-gold',
 'https://olympics.com/en/news/paris-2024-mens-basketball-chef-curry-dices-up-france-usa-fifth-gold-medal',
 'https://abcnews.go.com/US/wireStory/golden-steph-currys-late-barrage-seals-olympic-mens-112747998',
 'https://sports.yahoo.com/steph-curry-wear-no-4-075943808.html'],
 segments=segs)
json.dump(S,open(P+'script.json','w'),ensure_ascii=False,indent=1)
print(len(segs), sum(len(s['say'].split()) for s in segs))
