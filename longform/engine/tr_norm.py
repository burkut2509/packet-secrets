"""Turkish spoken-text normalisation for Chatterbox: names via sozluk, numbers to words.
Write `say` with suffixed numbers already in words (e.g. "iki bin dokuzda"); plain numbers, years, 19,5 and %40 are handled here."""
import re
from sozluk import D
D = dict(D)
D.update({"Hedo": "Hedo", "Orlando": "Orlando", "Magic": "Mecik", "Kings": "Kings", "Sacramento": "Sakramento",
          "Raptors": "Reptırs", "Suns": "Sans", "Clippers": "Klipırs", "Thunder": "Tandır", "Lakers": "Leykırs",
          "Stan Van Gundy": "Sten Ven Gandi", "Dwight Howard": "Dvayt Havırd", "Rashard Lewis": "Raşard Luis",
          "Jameer Nelson": "Camir Nelsın", "Peja Stojakovic": "Peya Stoyakoviç", "Chris Webber": "Kris Vebır",
          "Most Improved Player": "Most İmpruvd Pleyır", "All-Star": "Ol Star", "playoff": "pleyof", "Playoff": "Pleyof",
          "Fenerbahçe": "Fenerbahçe", "Efes": "Efes", "point forward": "poynt forvırd", "Mike Bibby": "Mayk Bibi",
          "Vlade Divac": "Vlade Divaç", "Los Angeles": "Los Encılıs", "Dirk Nowitzki": "Dirk Novitski", "Howard": "Havırd", "FIBA": "Fiba", "Rashard Lewis": "Raşard Luis", "Lewis": "Luis", "EuroLeague": "Yurolig", "Final Four": "Faynıl For", "Brother Hedo": "Bradır Hedo", "Amway": "Emvey", "Spurs": "Spörs", "San Antonio": "San Antonyo", "Cleveland": "Klivlınd", "LeBron": "Lebron", "Celtics": "Seltiks"})
D.update({'Michael Jordan': 'Maykıl Cordın', 'Jordan': 'Cordın', 'Michael Jordan Kupası': 'Maykıl Cordın Kupası', 'Bulls': 'Buls', 'North Carolina': 'Nort Karolayna', 'Georgetown': 'Corctaun', 'Larry Bird': 'Leri Börd', 'Bird': 'Börd', 'Craig Ehlo': 'Kreyg Elo', 'Ehlo': 'Elo', 'Scottie Pippen': 'Skati Pipın', 'Pippen': 'Pipın', 'Dennis Rodman': 'Denis Rodmın', 'Rodman': 'Rodmın', 'Phil Jackson': 'Fil Cekson', 'Karl Malone': 'Karl Malon', 'Utah': 'Yuta', 'Jazz': 'Caz', 'Birmingham Barons': 'Börmingım Berıns', 'White Sox': 'Vayt Saks', 'Wizards': 'Vizırds', 'Magic Johnson': 'Mecik Cansın', 'Laney': 'Leyni', 'Wilmington': 'Vilmingtın', 'Brooklyn': 'Bruklin', 'New York': 'Nyu York', 'The Shot': 'Dı Şat', 'Flu Game': 'Flu Geym', 'Hall of Fame': 'Hol of Feym', 'MVP': 'em vi pi', 'Chicago': 'Şikago', 'Cleveland': 'Klivlınd', 'Barselona': 'Barselona'})
D.update({'Kobe Bryant': 'Kobi Brayınt', 'Kobe': 'Kobi', "Kobe'nin": "Kobi'nin", 'Bryant': 'Brayınt', 'Joe Bryant': 'Co Brayınt', 'Lower Merion': 'Lovır Merion', 'Pennsylvania': 'Pensilvanya', 'Charlotte Hornets': 'Şarlot Hornets', 'Charlotte': 'Şarlot', "Shaquille O'Neal": 'Şakil O Nil', 'Shaq': 'Şak', 'Indiana Pacers': 'İndiyana Peysırs', 'Pacers': 'Peysırs', 'Philadelphia 76ers': 'Filadelfiya Seventi Siksırs', '76ers': 'Seventi Siksırs', 'New Jersey Nets': 'Nyu Cörsi Nets', 'Detroit Pistons': 'Ditroyt Pistıns', 'Miami Heat': 'Mayami Hit', 'Miami': 'Mayami', 'Dallas': 'Dalas', 'Mavericks': 'Mevıriks', 'Toronto': 'Toronto', 'Raptors': 'Reptırs', 'Wilt Chamberlain': 'Vilt Çembırleyn', 'Chamberlain': 'Çembırleyn', 'Pau Gasol': 'Pau Gasol', 'Boston Celtics': 'Bostın Seltiks', 'Orlando Magic': 'Orlando Mecik', 'Golden State Warriors': 'Golden Steyt Voryırs', 'Dear Basketball': 'Dir Basketbol', 'Bam Adebayo': 'Bem Adebayo', 'Finals MVP': 'Faynıls em vi pi', 'airball': 'erbol', 'Vlade Divac': 'Vlade Divaç', 'Pekin': 'Pekin', 'Londra': 'Londra', 'Oscar': 'Oskar'})
D.update({'Tim Duncan': 'Tim Dankın', 'Duncan': 'Dankın', 'St. Croix': 'Seynt Kroy', 'Saint Croix': 'Seynt Kroy', 'Hugo': 'Hyugo', 'Wake Forest': 'Veyk Forıst', 'Chris King': 'Kris King', 'Dave Odom': 'Deyv Odım', 'David Robinson': 'Deyvid Rabinsın', 'Robinson': 'Rabinsın', 'Gregg Popovich': 'Greg Popoviç', 'Popovich': 'Popoviç', 'New York Knicks': 'Nyu York Niks', 'Knicks': 'Niks', 'Avery Johnson': 'Eyvıri Cansın', 'Madison Square Garden': 'Medisın Skuer Gardın', 'New Jersey Nets': 'Nyu Cörsi Nets', 'New Jersey': 'Nyu Cörsi', 'Tony Parker': 'Toni Parkır', 'Parker': 'Parkır', 'Manu Ginobili': 'Manu Cinobili', 'Ginobili': 'Cinobili', 'Heat': 'Hit', 'Shane Battier': 'Şeyn Batiyey', 'Battier': 'Batiyey', 'Kawhi Leonard': 'Kavay Lenırd', 'Kawhi': 'Kavay', 'Ray Allen': 'Rey Elın', 'The Big Fundamental': 'Dı Big Fandımentıl', 'Twin Towers': 'Tvin Tavırs', 'LeBron James': 'Lebron Ceyms', 'Avrupa': 'Avrupa'})
D.update({'Seattle SuperSonics': 'Siyatıl Supırsoniks', 'SuperSonics': 'Supırsoniks', 'Seattle': 'Siyatıl', "Seattle'ı": "Siyatıl'ı", "Seattle'da": "Siyatıl'da", 'Sonics': 'Soniks', 'Gary Payton': 'Geri Peytın', 'Payton': 'Peytın', 'Shawn Kemp': 'Şon Kemp',
 'Nick Anderson': 'Nik Endırsın', 'Horace Grant': 'Horıs Grent', 'Will Perdue': 'Vil Pırdu', 'Toni Kukoč': 'Toni Kukoç', 'Kukoč': 'Kukoç', 'Steve Kerr': 'Stiv Kır', 'Ron Harper': 'Ron Harpır',
 'Luc Longley': 'Luk Longli', 'Golden State Warriors': 'Golden Steyt Voriırs', 'Warriors': 'Voriırs', 'United Center': 'Yunayted Sentır', 'George Karl': 'Corc Karl', 'Wilt Chamberlain': 'Vilt Çembırleyn',
 'Chamberlain': 'Çembırleyn', 'New Jersey': 'Nyu Cörsi', 'Los Angeles Lakers': 'Los Encılıs Leykırs', 'MVP': 'em vi pi', 'All-Star': 'Ol Star', 'Chicago': 'Şikago', 'Bulls': 'Buls'})
D.update({'Mehmet Okur': 'Mehmet Okur', 'Deron Williams': 'Deron Vilyıms', 'Williams': 'Vilyıms', 'Carlos Boozer': 'Karlos Buzır', 'Boozer': 'Buzır', 'Andrei Kirilenko': 'Andrey Kirilenko', 'Devin Brown': 'Devin Braun', 'Keith McLeod': 'Kiyt Mıklaud', 'McLeod': 'Mıklaud', 'David Stern': 'Deyvid Störn', 'Ray Allen': 'Rey Elın', 'Ben Wallace': 'Ben Volıs', 'Rasheed Wallace': 'Raşid Volıs', 'Golden State': 'Golden Steyt', 'Indiana Pacers': 'İndiyana Peysırs', 'Indiana': 'İndiyana', 'Las Vegas': 'Las Vegas', 'SuproLeague': 'Suprolig', 'Los Angeles Lakers': 'Los Encılıs Leykırs', 'Utah Jazz': 'Yuta Caz', 'New Jersey Nets': 'Nyu Cörsi Nets', 'Phoenix Suns': 'Finiks Sans', 'San Antonio Spurs': 'San Antonyo Spörs', 'Chicago Bulls': 'Şikago Buls', 'Detroit Pistons': 'Ditroyt Pistıns', 'Efes Pilsen': 'Efes Pilsen', 'Memo': 'Memo', 'MR': 'emar'})
D.update({'Stephen Curry': 'Stefın Kari', 'Stephen': 'Stefın', 'Curry': 'Kari', 'Dell Curry': 'Del Kari', 'Akron': 'Ekrın', 'Ohio': 'Ohayo', 'Davidson': 'Deyvidsın', 'Gonzaga': 'Gınzaga', 'Wisconsin': 'Viskonsin', 'Kansas': 'Kenzıs', 'Jason Richards': 'Ceysın Riçırds', 'Ricky Rubio': 'Riki Rubiyo', 'Jonny Flynn': 'Coni Flin', 'Larry Riley': 'Leri Rayli', 'Oklahoma City': 'Oklahoma Siti', 'Andre Iguodala': 'Andre İguodala', 'Kyrie Irving': 'Kayri Örving', 'Allen': 'Elın', 'James Harden': 'Ceyms Hardın', 'guardı': 'gardı', 'Sırbistan': 'Sırbistan'})
KS = sorted(D, key=len, reverse=True)
RX = re.compile("|".join(r"(?<!\w)" + re.escape(k) + r"(?!\w)" for k in KS))
B = ["", "bir", "iki", "üç", "dört", "beş", "altı", "yedi", "sekiz", "dokuz"]
O = ["", "on", "yirmi", "otuz", "kırk", "elli", "altmış", "yetmiş", "seksen", "doksan"]
def n(i):
    i = int(i)
    if i == 0: return "sıfır"
    out = []
    if i >= 1000:
        k = i // 1000; out.append("bin" if k == 1 else n(k) + " bin"); i %= 1000
    if i >= 100:
        h = i // 100; out.append("yüz" if h == 1 else B[h] + " yüz"); i %= 100
    if i >= 10: out.append(O[i // 10]); i %= 10
    if i: out.append(B[i])
    return " ".join(out)
ORD = {"bir": "birinci", "iki": "ikinci", "üç": "üçüncü", "dört": "dördüncü", "beş": "beşinci", "altı": "altıncı", "yedi": "yedinci",
       "sekiz": "sekizinci", "dokuz": "dokuzuncu", "on": "onuncu", "yirmi": "yirminci", "otuz": "otuzuncu", "kırk": "kırkıncı",
       "elli": "ellinci", "altmış": "altmışıncı", "yetmiş": "yetmişinci", "seksen": "sekseninci", "doksan": "doksanıncı", "yüz": "yüzüncü", "bin": "bininci"}
def ordn(i):
    w = n(i).split(); w[-1] = ORD[w[-1]]; return " ".join(w)
def nums(t):
    t = re.sub(r"%(\d+),(\d+)", lambda m: f"yüzde {n(m[1])} virgül {n(m[2])}", t)
    t = re.sub(r"%(\d+)", lambda m: "yüzde " + n(m[1]), t)
    t = re.sub(r"(\d+)\.(\d{3})\b", r"\1\2", t)
    t = re.sub(r"(\d+),(\d+)", lambda m: f"{n(m[1])} virgül {n(m[2])}", t)
    t = re.sub(r"(\d+)\.(?=\s+[a-zçğıöşü])", lambda m: ordn(m[1]), t)
    t = re.sub(r"(\d+)-(\d+)", lambda m: f"{n(m[1])} {n(m[2])}", t)
    t = re.sub(r"(\d+)'(?=[a-zçğıöşü])", lambda m: n(m[1]), t)
    return re.sub(r"\d+", lambda m: n(m[0]), t)
def spoken(t):
    t = RX.sub(lambda m: D[m[0]], t); t = nums(t)
    t = t.replace("’", "'").replace("“", "").replace("”", "").replace(";", ",")
    return re.sub(r"\s+", " ", t).strip()
def flat(t):
    return re.sub(r"[^a-zçğıöşü]", "", nums(t).replace("I", "ı").replace("İ", "i").lower())
