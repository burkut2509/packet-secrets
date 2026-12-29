"""Generates script.json for the Michael Jordan episode (kept so edits stay reproducible)."""
import json, pathlib
EP = pathlib.Path(__file__).parent
TL = [("1991", "1. yüzük"), ("1992", "2. yüzük"), ("1993", "3. yüzük"), ("1996", "4. yüzük"), ("1997", "5. yüzük"), ("1998", "6. yüzük")]
def tl(on, head="ŞAMPİYONLUKLAR"): return {"k": "timeline", "head": head, "items": [{"y": y, "t": t} for y, t in TL], "on": on}
def big(head, b, sub=None):
    c = {"k": "big", "head": head, "big": b}
    if sub: c["sub"] = sub
    return c
def stats(head, *items):
    c = {"k": "stats", "head": head, "items": [{"v": v, "l": l} for v, l in items]}
    if any(len(v) == 4 and v.isdigit() and v.startswith(("19", "20")) for v, _ in items): c["count"] = False  # years must not count up
    return c
def bl(head, items, on=None):
    c = {"k": "bullets", "head": head, "items": items}
    if on is not None: c["on"] = on
    return c
def ch(n, t): return {"k": "chapter", "n": n, "title": t}
def cmp(head, a, al, b, bl_): return {"k": "compare", "head": head, "a": {"t": a, "lines": al}, "b": {"t": b, "lines": bl_}}
MVP = {"k": "timeline", "head": "MVP SEZONLARI", "items": [{"y": y, "t": "MVP"} for y in ["1988", "1991", "1992", "1996", "1998"]]}

S = []
def s(say, card, show=None):
    d = {"say": say, "card": card}
    if show: d["show"] = show
    S.append(d)

# ---- hook
s("Altı kez NBA finaline çıktı ve altısını da kazandı.", {"k": "title", "kicker": "nba1o1 · EFSANELER", "title": "MICHAEL<br>JORDAN", "sub": "Altı final, altı yüzük"})
s("Üstelik altı finalin altısında da, finallerin en değerli oyuncusu seçildi.", stats("NBA FİNALLERİ", ("6", "final"), ("6", "şampiyonluk"), ("6", "Finals MVP")))
s("Bu video, birçok kişiye göre gelmiş geçmiş en iyi basketbolcu olan Michael Jordan'ın hikâyesi.",
  {"k": "player", "head": "EFSANELER", "name": "Michael Jordan", "surname": "JORDAN", "num": "23", "team": "CHI", "c1": "#CE1141", "c2": "#FFFFFF", "skin": "dark", "sub": "1963, Brooklyn · Shooting guard"})
s("Beş MVP ödülü, on sayı krallığı ve kariyeri boyunca maç başına 30,1 sayı.", stats("KARİYER", ("5", "MVP"), ("10", "sayı krallığı"), ("30,1", "sayı / maç")))
s("Ama bu hikâye, bir lise takımına seçilmeyen bir çocukla başlıyor.", big("BAŞLANGIÇ", "SEÇİLMEYEN ÇOCUK"))
s("Peki kadroya bile alınmayan bir lise öğrencisi, nasıl basketbolun en büyük ismi oldu? Hikâyeye en baştan başlayalım.", big("SORU", "NASIL?"))

# ---- 1
s("Birinci bölüm: Brooklyn'den North Carolina'ya.", ch(1, "BROOKLYN'DEN<br>NORTH CAROLINA'YA"))
s("Michael Jordan, 17 Şubat 1963'te New York'un Brooklyn semtinde doğdu.", big("DOĞUM", "17 ŞUBAT 1963", "Brooklyn, New York"))
s("Birkaç yıl sonra ailesiyle birlikte Kuzey Karolina'daki Wilmington şehrine taşındı.", big("ÇOCUKLUK", "WILMINGTON", "Kuzey Karolina"))
s("Burada Laney Lisesi'ne gitti ve bir yıl, okulun A takımına seçilmedi.", big("LANEY LİSESİ", "A TAKIMINA<br>SEÇİLMEDİ"))
s("Geleceğin en büyük yıldızı, o gün kadronun dışında kalmıştı.", big("O GÜN", "KADRO DIŞI"))
s("Ama pes etmedi, çalışmaya devam etti ve sonunda North Carolina Üniversitesi'ne gitti.", big("ÜNİVERSİTE", "NORTH CAROLINA", "Tar Heels"))
s("Henüz birinci sınıftayken, bin dokuz yüz seksen iki finalinde Georgetown ile karşılaştılar.", big("1982 NCAA FİNALİ", "NORTH CAROLINA<br>– GEORGETOWN"))
s("Maçın bitmesine on sekiz saniye kala, şutu o attı.", stats("SON SANİYELER", ("18", "saniye kala"), ("1", "şut")))
s("Top filelere gitti ve North Carolina, maçı altmış üçe altmış iki kazanarak şampiyon oldu.", stats("SONUÇ", ("63-62", "galibiyet"), ("1982", "NCAA şampiyonu")), "Top filelere gitti ve North Carolina, maçı 63-62 kazanarak şampiyon oldu.")
s("Jordan o sırada sadece on dokuz yaşındaydı.", big("YAŞ", "19"))
s("Kritik anda topu isteyen bir oyuncu, işte o gün doğmuştu.", big("İLK İŞARET", "BÜYÜK MAÇ<br>OYUNCUSU"))

# ---- 2
s("İkinci bölüm: Chicago'ya gelen çaylak.", ch(2, "CHICAGO'YA<br>GELEN ÇAYLAK"))
s("Bin dokuz yüz seksen dört NBA draftında Chicago Bulls, Jordan'ı üçüncü sıradan seçti.", stats("1984 NBA DRAFTI", ("1.", "tur"), ("3.", "sıra"), ("CHI", "Chicago Bulls")), "1984 NBA draftında Chicago Bulls, Jordan'ı 3. sıradan seçti.")
s("Yani ondan önce iki oyuncu seçilmişti. Bu, sonradan en çok konuşulan draft kararlarından biri olacaktı.", big("DRAFT", "3. SIRA"))
s("Aynı yıl, henüz üniversite oyuncusuyken, Amerika ile olimpiyat altın madalyası kazandı.", big("1984", "OLİMPİYAT ALTINI", "üniversite oyuncusu olarak"))
s("NBA'deki ilk sezonunda maç başına 28,2 sayı ve 6,5 ribauntla oynadı.", stats("ÇAYLAK SEZONU · 1984-85", ("28,2", "sayı / maç"), ("6,5", "ribaunt / maç")))
s("Sezon sonunda yılın çaylağı ödülünü kazandı.", big("1984-85", "YILIN ÇAYLAĞI"))
s("Havada asılı kalıyormuş gibi görünen smaçları, onu kısa sürede ligin en dikkat çeken oyuncularından biri yaptı.", big("OYUN TARZI", "HAVADA ASILI"))
s("Ama Bulls'un kadrosu, şampiyonluk için henüz çok uzaktı.", big("BULLS", "HENÜZ HAZIR DEĞİL"))
s("Jordan neredeyse her gece sayı atıyordu, ama tek bir oyuncunun yıldızlığı, pleyoflarda kazanmak için yetmiyordu.", big("SORUN", "TEK BAŞINA<br>YETMİYOR"))
s("20 Nisan 1986. Pleyofların ilk turu, rakip Larry Bird'lü Boston Celtics.", big("20 NİSAN 1986", "BOSTON – CHICAGO", "pleyof, ilk tur"))
s("Jordan o maçta tek başına 63 sayı attı.", stats("TEK MAÇTA", ("63", "sayı"), ("2", "uzatma")))
s("Bu, NBA pleyof tarihinin tek maçta en çok sayı rekoru olarak kayda geçti.", big("REKOR", "PLEYOF REKORU", "tek maçta 63 sayı"))
s("Bulls maçı iki uzatmada kaybetti. Ama maçtan sonra Larry Bird'ün söylediği cümle hâlâ hatırlanıyor:", big("LARRY BIRD", "MAÇTAN SONRA"))
s("Bu, Michael Jordan kılığına girmiş Tanrı'ydı.", big("LARRY BIRD", "\"MICHAEL JORDAN<br>KILIĞINDA TANRI\""))
s("Jordan bin dokuz yüz seksen yedi seksen sekiz sezonunda ilk MVP ödülünü kazandı.", stats("1987-88", ("MVP", "normal sezon"), ("1.", "MVP ödülü")), "Jordan 1987-88 sezonunda ilk MVP ödülünü kazandı.")
s("Aynı sezon yılın savunma oyuncusu da seçildi.", cmp("1987-88 · AYNI SEZON", "HÜCUM", ["Ligin MVP'si", "Sayı kralı"], "SAVUNMA", ["Yılın savunma oyuncusu"]))
s("Yani ligin en iyi hücumcusu, aynı zamanda en iyi savunmacısı olarak da ödüllendirilmişti.", big("İKİSİ BİRDEN", "HÜCUM + SAVUNMA"))

# ---- 3
s("Üçüncü bölüm: O şut ve ilk üçleme.", ch(3, "O ŞUT VE<br>İLK ÜÇLEME"))
s("7 Mayıs 1989, Cleveland. Pleyofların ilk turunda seri, beşinci ve son maça kalmıştı.", big("7 MAYIS 1989", "CLEVELAND – CHICAGO", "ilk tur, 5. ve son maç"))
s("Cleveland bir sayı öndeydi ve maçın bitmesine sadece üç saniye vardı.", stats("SON SANİYELER", ("3", "saniye"), ("-1", "Bulls geride")))
s("Jordan topu aldı, Craig Ehlo'nun önünde yükseldi ve son saniyede şutu soktu.", big("SON SANİYE", "JORDAN – EHLO"))
s("Bulls maçı yüz bire yüz kazandı. Jordan o gece 44 sayı attı.", stats("SONUÇ", ("101-100", "Bulls galibiyeti"), ("44", "Jordan'ın sayısı")), "Bulls maçı 101-100 kazandı. Jordan o gece 44 sayı attı.")
s("Bu basket bugün sadece The Shot, yani O Şut diye anılıyor.", big("TARİHE GEÇTİ", "\"THE SHOT\"", "O Şut"))
s("İki yıl sonra, bin dokuz yüz doksan birde, Bulls ilk kez NBA finaline çıktı.", big("1991", "İLK FİNAL"), "İki yıl sonra, 1991'de, Bulls ilk kez NBA finaline çıktı.")
s("Rakip, Magic Johnson'lı Los Angeles Lakers'tı.", cmp("1991 NBA FİNALİ", "BULLS", ["Michael Jordan", "ilk finali"], "LAKERS", ["Magic Johnson", "tecrübeli şampiyon"]))
s("Bulls seriyi dörde bir kazandı ve Jordan, finallerin en değerli oyuncusu seçildi.", stats("1991 FİNALİ", ("4-1", "seri"), ("MVP", "Finals MVP: Jordan")), "Bulls seriyi 4-1 kazandı ve Jordan, finallerin en değerli oyuncusu seçildi.")
s("O sezon normal sezonun MVP'si de oydu.", big("1990-91", "ÇİFTE MVP", "normal sezon + finaller"))
s("Yıllarca bireysel başarılarıyla konuşulan Jordan, sonunda takımıyla birlikte zirveye çıkmıştı.", big("1991", "ZİRVE"))
s("Sonraki iki sezonda da şampiyonluk yine Chicago'ya gitti.", tl(3), "Sonraki iki sezonda da (1992, 1993) şampiyonluk yine Chicago'ya gitti.")
s("Böylece art arda üç şampiyonluk geldi ve her finalde en değerli oyuncu yine Jordan oldu.", stats("İLK ÜÇLEME", ("3", "şampiyonluk"), ("3", "Finals MVP")))
s("Chicago Bulls artık ligin en çok konuşulan takımıydı ve Jordan, kariyerinin tam ortasındaydı.", big("1993", "LİGİN ZİRVESİ"))
s("Bu arada doksan iki yazında, Barselona'da Rüya Takım'la ikinci olimpiyat altınını da kazandı.", big("BARSELONA 1992", "RÜYA TAKIM", "ikinci olimpiyat altını"), "Bu arada 1992 yazında, Barselona'da Rüya Takım'la ikinci olimpiyat altınını da kazandı.")
s("Ve doksan üçte, otuz yaşındayken, herkesi şaşırtan bir karar verdi: basketbolu bıraktı.", big("1993", "VEDA", "30 yaşında"), "Ve 1993'te, 30 yaşındayken, herkesi şaşırtan bir karar verdi: basketbolu bıraktı.")

# ---- 4
s("Dördüncü bölüm: Beyzbol ve büyük dönüş.", ch(4, "BEYZBOL VE<br>BÜYÜK DÖNÜŞ"))
s("Doksan dörtte, dünyanın en iyi basketbolcusu bambaşka bir spora geçti: beyzbol.", big("1994", "BEYZBOL"), "1994'te, dünyanın en iyi basketbolcusu bambaşka bir spora geçti: beyzbol.")
s("Chicago White Sox'un alt lig takımı Birmingham Barons'ta oynadı.", big("ALT LİG", "BIRMINGHAM BARONS", "Chicago White Sox'un alt lig takımı"))
s("Basketbol dünyası, en büyük yıldızını bir beyzbol sahasında, sopayla görmeye alışmaya çalışıyordu.", big("ŞAŞKINLIK", "SOPA ELİNDE"))
s("Tek sezonunda vuruş ortalaması sıfır virgül iki yüz ikide kaldı.", stats("BEYZBOL · 1994", (".202", "vuruş ortalaması"), ("1", "sezon")), "Tek sezonunda vuruş ortalaması .202'de kaldı.")
s("Yani beyzbolda bir yıldız olamadı. Ve Chicago, onu sahada çok özlüyordu.", big("SONUÇ", "YILDIZ OLAMADI"))
s("Doksan beş baharında, sezonun bitmesine on yedi maç kala, kısa bir açıklama geldi: Ben döndüm.", big("1995", "\"I'M BACK\"", "Ben döndüm"), "1995 baharında, sezonun bitmesine 17 maç kala, kısa bir açıklama geldi: \"I'm back\", yani ben döndüm.")
s("Jordan, Bulls'a geri dönmüştü. Ama o sezon şampiyonluk gelmedi.", big("1994-95", "DÖNÜŞ", "ama şampiyonluk yok"))
s("Ama asıl büyük sezon, hemen ardından gelecekti.", big("SIRADAKİ SEZON", "TARİH YAZILACAK"))

# ---- 5
s("Beşinci bölüm: Yetmiş iki galibiyet ve ikinci üçleme.", ch(5, "72 GALİBİYET VE<br>İKİNCİ ÜÇLEME"))
s("Doksan beş doksan altı sezonunda Bulls, normal sezonu 72 galibiyet ve 10 yenilgiyle bitirdi.", stats("1995-96 BULLS", ("72", "galibiyet"), ("10", "yenilgi")), "1995-96 sezonunda Bulls, normal sezonu 72 galibiyet ve 10 yenilgiyle bitirdi.")
s("Bu, o güne kadar NBA tarihinin en iyi normal sezon derecesiydi.", big("O GÜNE KADAR", "LİG REKORU", "72-10"))
s("Jordan o sezon normal sezonun MVP'si, All-Star maçının MVP'si ve finallerin MVP'si oldu.", bl("1995-96 · ÜÇ ÖDÜL", ["Normal sezon MVP", "All-Star MVP", "Finals MVP"]))
s("Yanında Scottie Pippen ve Dennis Rodman vardı. Takımın koçu ise Phil Jackson'dı.", bl("1995-96 BULLS", ["Scottie Pippen", "Dennis Rodman", "Koç: Phil Jackson"]))
s("Rodman ribauntları topluyor, Pippen savunmada rakibin en iyi oyuncusunu takip ediyor, Jordan ise skoru taşıyordu.", bl("ROL DAĞILIMI", ["Rodman: ribaunt", "Pippen: savunma", "Jordan: skor"]))
s("Böylece dördüncü şampiyonluk geldi.", tl(4))
s("Doksan yedi finalinde rakip, Karl Malone'lu Utah Jazz'dı.", big("1997 NBA FİNALİ", "BULLS – JAZZ"), "1997 finalinde rakip, Karl Malone'lu Utah Jazz'dı.")
s("Seri iki iki eşitken oynanan beşinci maçtan önce Jordan hastaydı.", stats("1997 FİNALİ", ("2-2", "seri"), ("5.", "maç")), "Seri 2-2 eşitken oynanan beşinci maçtan önce Jordan hastaydı.")
s("Buna rağmen sahaya çıktı, 38 sayı attı ve Bulls maçı kazandı.", stats("5. MAÇ", ("38", "sayı"), ("1", "galibiyet")))
s("Bu maç tarihe Flu Game, yani Grip Maçı olarak geçti.", big("TARİHE GEÇTİ", "\"FLU GAME\"", "Grip Maçı"))
s("Bulls altıncı maçı da kazandı ve beşinci şampiyonluğunu aldı.", tl(5))

# ---- 6
s("Altıncı bölüm: Son şut.", ch(6, "SON<br>ŞUT"))
s("Doksan sekiz finali de yine Utah Jazz'a karşı oynandı.", big("1998 NBA FİNALİ", "YİNE JAZZ"), "1998 finali de yine Utah Jazz'a karşı oynandı.")
s("Altıncı maç, on dört Haziran doksan sekiz. Utah, son saniyelere bir sayı önde girdi.", big("14 HAZİRAN 1998", "6. MAÇ", "Jazz bir sayı önde"), "Altıncı maç, 14 Haziran 1998. Utah, son saniyelere bir sayı önde girdi.")
s("Jordan önce savunmada Karl Malone'un elinden topu çaldı.", big("SAVUNMA", "TOP ÇALMA", "Karl Malone"))
s("Sonra topu karşı tarafa taşıdı ve maçın bitmesine 5,2 saniye kala şutunu attı.", stats("SON ŞUT", ("5,2", "saniye kala"), ("2", "sayı")))
s("Skor seksen yediye seksen altı oldu. Bulls altıncı şampiyonluğunu kazandı.", stats("SONUÇ", ("87-86", "Bulls galibiyeti"), ("6.", "şampiyonluk")), "Skor 87-86 oldu. Bulls altıncı şampiyonluğunu kazandı.")
s("Jordan o maçta 45 sayı attı.", stats("6. MAÇ", ("45", "sayı")))
s("Ve yine finallerin en değerli oyuncusu seçildi. Altı finalde, altı ödül.", tl(6))
s("Bulls, ikinci kez üç yıl üst üste şampiyon olmuştu. İkinci üçleme de tamamlanmıştı.", stats("İKİNCİ ÜÇLEME", ("1996", "4. yüzük"), ("1997", "5. yüzük"), ("1998", "6. yüzük")))
s("Bu şut, Jordan'ın Bulls formasıyla attığı son şut oldu.", big("BULLS'TA", "SON ŞUT"))
s("Ama hikâye orada bitmedi. İki bin birde, bu kez Washington Wizards formasıyla bir kez daha döndü.", big("2001", "WASHINGTON WIZARDS"), "Ama hikâye orada bitmedi. 2001'de, bu kez Washington Wizards formasıyla bir kez daha döndü.")
s("İki sezon oynadı ve iki bin üçte, kırk yaşında, basketbolu son kez bıraktı.", stats("WIZARDS", ("2", "sezon"), ("40", "yaşında veda")), "İki sezon oynadı ve 2003'te, 40 yaşında, basketbolu son kez bıraktı.")

# ---- 7
s("Yedinci bölüm: Miras.", ch(7, "MİRAS"))
s("Michael Jordan normal sezonda toplam 32.292 sayı attı.", stats("KARİYER", ("32.292", "sayı"), ("30,1", "sayı / maç")))
s("Bu sayılar tek başına bile etkileyici. Ama asıl fark, bu sayıların en büyük maçlarda, en kritik anlarda gelmesiydi.", big("ASIL FARK", "KRİTİK ANLAR"))
s("Maç başına 30,1 sayı ortalaması, NBA tarihinin en yüksek kariyer sayı ortalaması.", big("SAYI ORTALAMASI", "30,1", "NBA tarihinin en yüksek kariyer ortalaması"))
s("On sayı krallığının yedisini üst üste kazandı.", stats("SAYI KRALLIĞI", ("10", "toplam"), ("7", "üst üste")))
s("Beş kez normal sezonun MVP'si seçildi.", MVP)
s("On dört kez All-Star oldu, iki olimpiyat altını kazandı.", stats("DAHA FAZLASI", ("14", "All-Star"), ("2", "olimpiyat altını")))
s("İki bin dokuzda Basketbol Onur Listesi'ne, yani Hall of Fame'e girdi.", big("2009", "HALL OF FAME", "Basketbol Onur Listesi"), "2009'da Basketbol Onur Listesi'ne, yani Hall of Fame'e girdi.")
s("İki bin yirmi ikide ise NBA, normal sezon MVP kupasına onun adını verdi: Michael Jordan Kupası.", big("2022", "MICHAEL JORDAN<br>KUPASI", "normal sezon MVP ödülü"), "2022'de ise NBA, normal sezon MVP kupasına onun adını verdi: Michael Jordan Kupası.")
s("Yani bugün MVP seçilen her oyuncu, eline Jordan'ın adını taşıyan bir kupa alıyor.", big("BUGÜN", "HER MVP", "Jordan'ın adını taşıyan kupayı alıyor"))
s("Ama belki de en büyük mirası sayılar değil.", big("MİRAS", "SAYILARIN ÖTESİ"))
s("Kritik anda topu isteyen, son şutu atmaktan korkmayan oyuncu fikri, onunla bir ölçüye dönüştü.", bl("JORDAN STANDARDI", ["Kritik anda topu iste", "Son şuttan korkma", "Finalde kazan"]))
s("Bugün bir yıldız büyük bir maçı tek başına çevirdiğinde, ilk karşılaştırılan isim hâlâ o.", big("BUGÜN BİLE", "İLK KIYAS: JORDAN"))
s("Sence Jordan'ın en büyük anı hangisi: Cleveland'daki o şut mu, Grip Maçı mı, yoksa Utah'a karşı son şut mu? Yorumlara yaz.",
  bl("SENCE HANGİSİ?", ["1989: The Shot", "1997: Grip Maçı", "1998: Son şut"]),
  "Sence Jordan'ın en büyük anı hangisi: Cleveland'daki o şut mu (1989), Grip Maçı mı (1997), yoksa Utah'a karşı son şut mu (1998)? Yorumlara yaz.")
s("Efsaneler serisinin sonraki bölümleri için kanala abone ol.", big("nba1o1", "ABONE OL", "Efsaneler serisi devam ediyor"))

SRC = [
 "https://www.nba.com/history/legends/profiles/michael-jordan",
 "https://sports.yahoo.com/60-michael-jordan-facts-basketball-061301248.html",
 "https://www.wikiwand.com/en/articles/Career_achievements_of_Michael_Jordan",
 "https://www.encyclopedia.com/people/sports-and-games/sports-biographies/michael-jeffrey-jordan",
 "https://www.nba.com/news/history-finals-moments-jordan-flu-game-1997",
 "https://www.thescore.com/news/778745",
 "https://www.nba.com/news/history-finals-moments-michael-jordan-last-shot-1998",
 "https://www.espn.com/blog/chicago-bulls/post/_/id/14392/happy-anniversary-mjs-final-bulls-shot",
 "https://www.wikiwand.com/en/articles/The_Last_Shot_(basketball)",
 "https://www.si.com/nba/2015/05/07/michael-jordan-craig-ehlo-shot",
 "https://www.wikiwand.com/en/The_Shot",
 "https://thescore.com/nba/news/1022442",
 "https://www.nba.com/history/season-recap/1990-91",
 "https://www.chipublib.org/1991-chicago-bulls-won-nba-championship",
 "https://www.si.com/nba/bulls/old-school/god-disguised-as-michael-jordan-was-the-only-explanation-for-a-historic-performance",
 "https://andscape.com/features/the-day-larry-bird-said-its-just-god-disguised-as-michael-jordan/",
 "https://pr.nba.com/nba-unveils-the-michael-jordan-trophy-to-be-awarded-to-the-kia-nba-most-valuable-player",
 "https://www.washingtontimes.com/news/2022/dec/13/nba-rebrands-renames-its-mvp-award-after-michael-j/",
]
D = {"channel": "nba", "title": "Michael Jordan: Altı Final, Altı Yüzük", "intro_chapter": "Giriş", "right": "EFSANELER",
     "squeeze": 0.16, "tempo": 1.06, "gap": [0.04, 0.12],
     "thumb": {"kicker": "EFSANELER", "title": "MICHAEL<br>JORDAN", "sub": "nba1o1", "right": "6 FİNAL\n6 YÜZÜK\n6 FINALS MVP\n32.292 SAYI", "rfont": "Anton", "rsize": 78, "size": 120},
     "sources": SRC, "segments": S}
(EP / "script.json").write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n")
print(len(S), "segments", sum(len(x["say"].split()) for x in S), "words")
