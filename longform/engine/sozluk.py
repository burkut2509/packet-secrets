import re
D={"NBA Cup":"enbiey kap","All-NBA":"ol enbiey","NBA":"enbiey","double-double":"dabıl dabıl","triple-double":"tripıl dabıl","fantasy":"fentezi","buy-low":"bay lov","draft":"draft",
"Orlando":"Orlando","Philadelphia":"Filadelfiya","Brooklyn":"Bruklin","Detroit":"Ditroyt","Charlotte":"Şarlot","Toronto":"Toronto","Boston":"Bostın","Washington":"Vaşingtın","Cleveland":"Klivlınd","Portland":"Portlınd","Phoenix":"Finiks","Houston":"Hyustın","Milwaukee":"Milvoki","Minnesota":"Minesota","San Antonio":"San Antonyo","Denver":"Denvır","Chicago":"Şikago",
"Magic":"Mecik","Nets":"Nets","Pistons":"Pistıns","Hornets":"Hornets","Raptors":"Reptırs","Celtics":"Seltiks","Wizards":"Vizırds","Spurs":"Spörs","Cavaliers":"Kavılirs","Nuggets":"Nagıts","Trail Blazers":"Treyl Bleyzırs","Suns":"Sans","Rockets":"Rakıts","Bucks":"Baks","Lakers":"Leykırs","Timberwolves":"Timbırvulvs",
"Wembanyama":"Vembanyama","Wemby":"Vembi","Franz Wagner":"Frans Vagner","Franz":"Frans","Doncic":"Donçiç","Suggs":"Sags","Jalen":"Ceylın","Anthony Black":"Entıni Blek","Desmond Bane":"Dezmınd Beyn","Goga Bitadze":"Goga Bitadze","Tyrese Maxey":"Tayris Meksi","LeBron James":"Lebron Ceyms","Joel Embiid":"Coel Embid","Edgecombe":"Eckom","VJ":"vi cey",
"Julius Randle":"Culyıs Rendıl","Cade Cunningham":"Keyd Kaningım","Scottie Barnes":"Skati Barns","Quickley":"Kuikli","Immanuel":"İmenyuıl","Austin Reaves":"Ostin Rivs","Devin Booker":"Devin Bukır","Kevin Durant":"Kevin Durent","LaMelo Ball":"Lamelo Bol","Gobert":"Gober","Rudy":"Rudi","Jokic":"Yokiç","Nikola":"Nikola","Ja Morant":"Ca Morent","James Harden":"Ceyms Hardın","Donovan Mitchell":"Danıvın Miçıl"}
def oku(t):
    ks=sorted(D,key=len,reverse=True)
    return re.sub('|'.join(r'(?<!\w)'+re.escape(k)+r'(?!\w)' for k in ks),lambda m:D[m[0]],t)
