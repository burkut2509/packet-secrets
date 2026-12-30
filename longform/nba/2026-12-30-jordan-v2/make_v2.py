import json
S=json.load(open('/home/claude/packet-secrets/longform/nba/2026-12-29-x-jordan/script.json'));G=S['segments']
J=dict(team='CHI',num='23',surname='JORDAN',skin='dark',bald=True);Y=dict(J);Y.pop('bald')
U=dict(team='UNC',num='23',surname='JORDAN',skin='dark');W=dict(J,team='WAS');K=dict(team='GEN',skin='dark')
EH=dict(team='CLE',num='3',skin='light');RU=dict(team='UTA',num='3',skin='dark');MA=dict(team='UTA',num='32',surname='MALONE',skin='dark');MG=dict(team='LAL',num='32',surname='JOHNSON',skin='medium');BI=dict(team='BOS',num='33',surname='BIRD',skin='light',hair='#C9A35A')
PI=dict(team='CHI',num='33',surname='PIPPEN',skin='dark',name='PIPPEN');RO=dict(team='CHI',num='91',surname='RODMAN',skin='medium',hair='#C6D531',name='RODMAN')
D={'def':None}
def sh(p,d=None,**k): return dict(k='shot',player=p,**({'def':d} if d else {}),**k)
def dr(p,d=None,**k): return dict(k='dribble',player=p,**({'def':d} if d else {}),**k)
TR=[dict(y=str(y)) for y in(1991,1992,1993,1996,1997,1998)]
art=lambda i,a:G[i]['card'].update(art=a)
C={
0:dict(k='title',kicker='nba1o1 · EFSANELER',title='MICHAEL<br>JORDAN',sub='Altı final, altı yüzük',player=J,pose='shoot'),
1:dict(k='trophies',head='6 FİNAL · 6 ŞAMPİYONLUK · 6 FINALS MVP',items=TR),
4:dict(k='bench',bg='street',head='BAŞLANGIÇ',big='SEÇİLMEYEN<br>ÇOCUK',player=K),
6:dict(player=U,pose='dribA'),
7:dict(k='big',head='DOĞUM',big='BROOKLYN',sub='New York',art=dict(k='calendar',m='ŞUBAT',d='17',y='1963')),
8:dict(k='route',head='ÇOCUKLUK',stops=[dict(x=1380,y=430,t='BROOKLYN',s='New York'),dict(x=560,y=630,t='WILMINGTON',s='Kuzey Karolina')]),
9:dict(k='bench',bg='street',head='LANEY LİSESİ',big='A TAKIMINA<br>SEÇİLMEDİ',player=K),
10:dict(k='walk',bg='street',away=True,head='O GÜN',big='KADRO DIŞI',player=dict(team='GEN',skin='dark')),
11:dr(U,head='ÜNİVERSİTE',big='NORTH<br>CAROLINA',sub='Tar Heels'),
12:dict(k='duel',head='1982 NCAA FİNALİ',big='NORTH<br>CAROLINA –<br>GEORGETOWN',size=88,a=U,b=dict(team='GTN',skin='dark')),
13:sh(U,dict(team='GTN',skin='dark'),head='SON SANİYELER',big='18 SANİYE<br>KALA'),
14:dict(k='cheer',head='1982 NCAA FİNALİ',big='63-62',size=170,sub='Şampiyon: North Carolina',players=[U]),
17:dict(player=Y,pose='dribB'),
19:dict(k='roster',head='1984 DRAFTI',items=[dict(team='GEN',num='1',skin='dark',name='1.'),dict(team='GEN',num='2',skin='dark',name='2.'),dict(Y,name='3.',role='JORDAN')]),
23:dict(k='dunk',head='OYUN TARZI',big='HAVADA<br>ASILI',player=Y),
24:dict(k='walk',away=True,head='BULLS',big='HENÜZ<br>HAZIR DEĞİL',player=Y),
25:dr(Y,dict(team='GEN',skin='dark'),head='SORUN',big='TEK BAŞINA<br>YETMİYOR'),
26:dict(k='duel',head='20 NİSAN 1986 · PLEYOF',big='BOSTON –<br>CHICAGO',a=Y,b=BI),
27:sh(Y,dict(team='BOS',skin='light'),head='TEK MAÇTA',big='63 SAYI',size=150),
33:dr(Y,dict(team='GEN',skin='medium'),head='İKİSİ BİRDEN',big='HÜCUM +<br>SAVUNMA'),
34:dict(player=J,pose='shoot'),
35:dict(k='duel',head='7 MAYIS 1989 · 5. MAÇ',big='CLEVELAND –<br>CHICAGO',a=J,b=dict(EH,surname='EHLO')),
36:dict(k='clock',head='SON SANİYELER',big='1 SAYI<br>GERİDE',**{'from':3,'to':3},board=dict(a='CHI',b='CLE',sa=99,sb=100,per='4. ÇEYREK',clock='3')),
37:sh(J,EH,head='SON SANİYE',big='JORDAN –<br>EHLO',size=92,board=dict(a='CHI',b='CLE',sa=[99,101],sb=100,clock=[3,0],span=2.8,at=2.8,per='4. ÇEYREK')),
38:dict(k='cheer',head='JORDAN: 44 SAYI',big='101-100',size=170,players=[J]),
39:sh(J,EH,head='TARİHE GEÇTİ',big='"THE SHOT"',sub='O Şut'),
40:dict(k='walk',head='1991',big='İLK FİNAL',player=J),
41:dict(k='duel',head='1991 NBA FİNALİ',big='BULLS –<br>LAKERS',a=J,b=MG),
42:dict(k='cheer',trophy=1,head='1991 FİNALİ · FINALS MVP',big='4-1',size=190,players=[J]),
44:dict(k='cheer',head='1991',big='ZİRVE',size=170,players=[PI,J]),
45:dict(k='trophies',head='ŞAMPİYONLUKLAR',items=TR,on=3),
47:dict(k='dunk',head='1993',big='LİGİN<br>ZİRVESİ',player=J),
49:dict(k='walk',away=True,head='1993 · 30 YAŞINDA',big='VEDA',size=170,player=J),
51:dict(k='bat',bg='diamond',head='1994',big='BEYZBOL',player=dict(skin='dark')),
52:dict(k='walk',bg='diamond',head='ALT LİG',big='BIRMINGHAM<br>BARONS',size=104,sub="Chicago White Sox'un alt lig takımı",player=dict(team='BASE',num='45',surname='JORDAN',skin='dark',bald=True)),
53:dict(k='bat',bg='diamond',miss=True,head='ŞAŞKINLIK',big='SOPA<br>ELİNDE',player=dict(skin='dark')),
54:dict(k='bat',bg='diamond',miss=True,head='1994 · TEK SEZON',big='.202',size=170,sub='vuruş ortalaması',player=dict(skin='dark')),
55:dict(k='bench',bg='diamond',head='SONUÇ',big='YILDIZ<br>OLAMADI',player=dict(team='BASE',skin='dark',bald=True)),
57:dict(k='walk',head='1994-95',big='DÖNÜŞ',size=160,sub='ama şampiyonluk yok',player=dict(J,num='45')),
58:dr(J,head='SIRADAKİ SEZON',big='TARİH<br>YAZILACAK'),
50:dict(player=dict(team='BASE',skin='dark',num='45',surname='JORDAN',bald=True),pose='stand'),
59:dict(player=J,pose='cheer'),
61:dict(k='cheer',head='O GÜNE KADAR',big='LİG<br>REKORU',players=[RO,J,PI]),
63:dict(k='roster',head='1995-96 BULLS · KOÇ: PHIL JACKSON',items=[PI,dict(J,name='JORDAN'),RO]),
64:dict(k='roster',head='ROL DAĞILIMI',items=[dict(RO,role='ribaunt'),dict(PI,role='savunma'),dict(J,name='JORDAN',role='skor')]),
65:dict(k='trophies',head='ŞAMPİYONLUKLAR',items=TR,on=4),
66:dict(k='duel',head='1997 NBA FİNALİ',big='BULLS –<br>JAZZ',a=J,b=MA),
67:dict(k='bench',head='1997 FİNALİ · 5. MAÇ',big='SERİ 2-2,<br>JORDAN<br>HASTA',size=100,player=J),
68:sh(J,RU,head='5. MAÇ',big='38 SAYI',size=150),
69:dict(k='walk',head='TARİHE GEÇTİ',big='"FLU GAME"',size=120,sub='Grip Maçı',player=J),
70:dict(k='trophies',head='ŞAMPİYONLUKLAR',items=TR,on=5),
71:dict(player=J,pose='follow'),
72:dict(k='duel',head='1998 NBA FİNALİ',big='YİNE<br>JAZZ',size=130,a=J,b=MA),
73:dict(k='big',head='UTAH · JAZZ BİR SAYI ÖNDE',big='6. MAÇ',art=dict(k='calendar',m='HAZİRAN',d='14',y='1998')),
74:dr(MA,dict(J,flip=True),head='SAVUNMA',big='TOP<br>ÇALMA',sub='Karl Malone'),
75:sh(J,RU,head='SON ŞUT',big='5,2 SANİYE<br>KALA',size=100,board=dict(a='CHI',b='UTA',sa=[85,87],sb=86,per='4. ÇEYREK',at=2.6)),
76:dict(k='cheer',trophy=1,head='ALTINCI ŞAMPİYONLUK',big='87-86',size=170,players=[J]),
78:dict(k='trophies',ring=True,head='6 FİNAL · 6 FINALS MVP',items=TR,on=6),
79:dict(k='cheer',head='1996 · 1997 · 1998',big='İKİNCİ<br>ÜÇLEME',players=[RO,J,PI]),
80:sh(J,RU,head="BULLS'TA",big='SON ŞUT',size=140),
81:dict(k='walk',head='2001',big='WASHINGTON<br>WIZARDS',size=104,player=W),
82:dict(k='walk',away=True,head='2003 · 40 YAŞINDA',big='SON VEDA',size=130,player=W),
83:dict(player=J,pose='stand'),
85:sh(J,dict(team='GEN',skin='medium'),head='ASIL FARK',big='KRİTİK<br>ANLAR'),
94:G[94]['card']|{'art':'ball'},
95:dict(k='walk',head='BUGÜN BİLE',big='İLK KIYAS:<br>JORDAN',player=J),
97:dr(J,head='nba1o1',big='ABONE OL',size=150,sub='Efsaneler serisi devam ediyor')}
for i,c in C.items():
    if 'k' in c: G[i]['card']=c
    else: G[i]['card'].update(c)
med=lambda t,c='#C8102E':dict(k='medal',t=t,c=c)
for i,a in {3:'star',5:'q',15:dict(k='jersey',team='UNC',name='JORDAN',num='23'),16:'star',18:dict(k='jersey',team='CHI',name='JORDAN',num='23'),20:med('1','#1B2A5B'),21:'ball',22:'trophy',28:'medal',29:'mic',30:'mic',31:'trophy',43:'trophy',46:'ring',48:med('1','#1B2A5B'),54:None,56:'mic',60:dict(k='jersey',team='CHI',name='BULLS',num='72'),62:'trophy',77:'ball',84:'ball',86:'star',87:'star',89:med('1','#1B2A5B'),90:'star',91:'trophy',92:'trophy',93:'ring',96:'q'}.items():
    if a: G[i]['card']['art']=a
G[43]['card']['size']=1
G[28]['card']['art']=dict(k='medal',t='63')
for i,g in enumerate(G):
    if g['card'].get('art')=='medal': g['card']['art']=med('1')
S['thumb']=dict(kicker='MICHAEL JORDAN',title='6 FİNAL<br>6 YÜZÜK',sub='NASIL?',player=J,pose='shoot',y=760,s=1.95)
S['engine']=2;S['seed']=0
json.dump(S,open('/tmp/jv2/script.json','w'),ensure_ascii=False,indent=1)
