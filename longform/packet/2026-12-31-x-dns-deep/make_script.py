import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, 'out')
def rd(f, W=80, drop_blank=False):
    L = []
    for l in open(os.path.join(O, f)).read().rstrip('\n').split('\n'):
        l = l.rstrip().expandtabs(8)
        if drop_blank and not l: continue
        # whole lines: engine v2 (scenes.js wrapL) wraps long ones at spaces since 2027-01-01
        L.append(l)
    return L
NO = [dict(id='laptop', t='laptop', s='192.0.2.10'), dict(id='resolver', t='resolver', s='192.0.2.53'),
      dict(id='root', t='root server', s='198.51.100.1'), dict(id='tld', t='.test server', s='198.51.100.2'),
      dict(id='ns1', t='ns1 (authoritative)', s='198.51.100.3'), dict(id='web', t='web server', s='203.0.113.80')]
def T(say, on, cmd, f, head, hl=None, show=None, where=True, hold=1.0, W=80):
    out = rd(f, W); c = dict(k='term', cmd=cmd, out=out, prompt=on + '$', head=head)
    if hl: c['hl'] = hl
    if where and max(map(len, out + [cmd + '      '])) <= 78 and len(out) <= 12: c['where'] = dict(on=on, nodes=NO)
    s = dict(say=say, card=c, hold=hold)
    if show: s['show'] = show
    return s
TOPO = dict(nodes=[dict(id='laptop', x=200, y=180, label='your laptop', sub='192.0.2.10', w=280),
                   dict(id='resolver', x=200, y=520, label='resolver', sub='192.0.2.53 · Unbound', w=320),
                   dict(id='root', x=900, y=130, label='root server', sub='198.51.100.1', w=290),
                   dict(id='tld', x=900, y=370, label='.test server', sub='198.51.100.2', w=290),
                   dict(id='ns1', x=900, y=610, label='ns1 · authoritative', sub='198.51.100.3', w=330),
                   dict(id='web', x=1520, y=370, label='web server', sub='203.0.113.80', w=290)],
            links=[['laptop', 'resolver'], ['resolver', 'root'], ['resolver', 'tld'], ['resolver', 'ns1'], ['laptop', 'web']])
def topo(head, pkts, hl=None):
    c = dict(k='topo', head=head, **json.loads(json.dumps(TOPO)), pkts=pkts)
    if hl: c['hl'] = hl
    return c
HS = [dict(t='Laptop', s='192.0.2.10'), dict(t='Resolver', s='192.0.2.53'), dict(t='Root', s='.1'), dict(t='.test', s='.2'), dict(t='ns1', s='.3')]
S = []
A = lambda say, card, **k: S.append(dict(say=say, card=card, **k))
WWW = 'www.packetsecrets.test'

def grab(f, rx): return re.search(rx, open(os.path.join(O, f)).read()).group(1)
Q1 = int(grab('02_dig_first.txt', r'Query time: (\d+) msec')); Q2 = int(grab('04_dig_second.txt', r'Query time: (\d+) msec'))
T2 = int(grab('04_dig_second.txt', r'test\.\s+(\d+)\s+IN\s+A')); T3 = int(grab('04_dig_answer_only.txt', r'test\.\s+(\d+)\s+IN'))
TC = int(grab('05_dig_www_cached.txt', r'test\.\s+(\d+)\s+IN')); SF = int(grab('05_dig_servfail.txt', r'Query time: (\d+) msec'))
import datetime as _d
_w = lambda f: _d.datetime.strptime(grab(f, r'WHEN: \w+ (\w+ \d+ [\d:]+)'), '%b %d %H:%M:%S')
DT = int((_w('04_dig_second.txt') - _w('02_dig_first.txt')).total_seconds())
ON = ['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen']
TE = ['','','twenty','thirty','forty','fifty','sixty','seventy','eighty','ninety']
def w2(n): return ON[n] if n < 20 else TE[n // 10] + ('' if n % 10 == 0 else ' ' + ON[n % 10])
def ttlw(n): return w2(n) if n < 100 else ON[n // 100] + (' hundred' if n % 100 == 0 else ' ' + (w2(n % 100) if n % 100 >= 10 else 'oh ' + ON[n % 100]))
def ms(n): return ON[n] + (' millisecond' if n == 1 else ' milliseconds')
# ---------------- intro
A("You type a name, and in a blink your laptop knows where to go. But your laptop asked exactly one machine. So who did that machine ask?",
  topo('ONE QUESTION, MANY SERVERS', [['laptop', 'resolver', 'A?'], ['resolver', 'root', 'A?'], ['resolver', 'tld', 'A?'], ['resolver', 'ns1', 'A?'], ['ns1', 'resolver', '203.0.113.80'], ['resolver', 'laptop', '203.0.113.80']], hl=['resolver']))
A("Today we build a tiny private internet with its own root server, follow one DNS lookup hop by hop, and then break it twice.",
  dict(k='title', kicker='PACKET SECRETS · LAB', title='What really<br>happens in<br>a DNS lookup', sub='resolver · root · TLD · authoritative', art='globe'))
A("Everything on screen comes from a real Linux lab, running BIND and Unbound, the same DNS software used on real networks. No simulator, and no output typed by hand.",
  dict(k='big', head='RULE', big='REAL OUTPUT<br>ONLY', size=1, sub='network namespaces · BIND · Unbound · dig · tcpdump', art='laptop'))
# ---------------- part 1
A("Part one: the cast.", dict(k='chapter', n=1, title='The cast', art='server'))
A("Six machines. Your laptop. A recursive resolver, the server that does the searching. And three servers that each know one slice of the name: the root, the dot test server, and n s one, which holds the actual record. Plus the web server we want to reach.",
  topo('THE LAB', [['laptop', 'resolver', 'query'], ['resolver', 'root', '?'], ['resolver', 'tld', '?'], ['resolver', 'ns1', '?']], hl=['resolver']),
  show="Six machines. Your laptop. A recursive resolver, the server that does the searching. And three servers that each know one slice of the name: the root, the .test server, and ns1, which holds the actual record. Plus the web server we want to reach.")
A("Two very different jobs. The resolver asks questions on your behalf and remembers the answers. Authoritative servers never search: they only answer for their own zone.",
  dict(k='compare', head='TWO KINDS OF DNS SERVER', a=dict(t='RESOLVER', lines=['Asks for you', 'Follows referrals', 'Caches answers']), b=dict(t='OWNERS', lines=['Authoritative', 'Answer their zone', 'Never search']), art='server'))
A("Dot test is a top level domain reserved for testing, so nothing here can clash with the real internet.",
  dict(k='big', head='WHY .TEST?', big='RESERVED<br>FOR LABS', size=1, sub='.test is reserved for testing (RFC 2606)', art='shield'),
  show=".test is a top-level domain reserved for testing, so nothing here can clash with the real internet.")
S.append(T("The laptop's whole DNS knowledge is one line: a single nameserver, one nine two dot zero dot two dot fifty three. That's the resolver.", 'laptop',
           'cat /etc/resolv.conf', '01_resolv_conf.txt', 'ALL THE LAPTOP KNOWS', hl=['192.0.2.53'],
           show="The laptop's whole DNS knowledge is one line: a single nameserver, 192.0.2.53. That's the resolver."))
A("At home that address usually points at your router or your provider. The resolver itself knows even less about our name. It has a single hint: the address of the root server.",
  dict(k='pkt', head="The resolver's starting point", hl=[1], fields=[dict(n='CACHE', v=['empty'], w=1), dict(n='ROOT HINT', v=['a.root-servers.test', '198.51.100.1'], w=1.6), dict(n='WWW ADDRESS', v=['unknown'], w=1)]))
# ---------------- part 2
A("Part two: one question.", dict(k='chapter', n=2, title='One question', art='laptop'))
A("Guess first. To find www dot packet secrets dot test from an empty cache, how many servers will the resolver ask?",
  dict(k='big', head='GUESS FIRST', big='HOW MANY<br>SERVERS?', size=1, sub='empty cache · ' + WWW, art='q'),
  show="Guess first. To find www.packetsecrets.test from an empty cache, how many servers will the resolver ask?")
S.append(T(f"The laptop runs dig. Status: no error. The answer: two oh three dot zero dot one thirteen dot eighty, with a time to live of three hundred. Query time: {ms(Q1)}." + (" Remember that number." if Q1 > Q2 else " Every server here sits on one machine, so even several hops are instant. Watch the packets instead."), 'laptop',
           'dig +nocmd +noedns +noquestion ' + WWW, '02_dig_first.txt', 'THE FIRST LOOKUP', hl=['status: NOERROR', '203.0.113.80', f'Query time: {Q1} msec'], where=False,
           show=f"The laptop runs dig. Status: NOERROR. The answer: 203.0.113.80, with a time to live of 300. Query time: {Q1} ms." + (" Remember that number." if Q1 > Q2 else " Every server here sits on one machine, so even several hops are instant. Watch the packets instead.")))
S.append(T("Now the same lookup, captured on the resolver. One question comes in from the laptop. Then the resolver sends four questions of its own, to three different servers, before it answers.", 'resolver',
           "tcpdump -n -t -i eth0 -l 'udp port 53'", '02_tcpdump_resolver.txt', 'CAPTURE ON THE RESOLVER', hl=['198.51.100.1.53', '198.51.100.2.53', '198.51.100.3.53'], where=False, W=86))
A("Read it as a ladder. First the resolver checks its list of root servers. Then it asks the root about dot test, the dot test server about packet secrets dot test, and finally n s one for the full name. Only n s one has the answer.",
  dict(k='seq', head='One lookup, four hops', hosts=HS, msgs=[dict(f=0, t=1, l='A? www…'), dict(f=1, t=2, l='NS? .'), dict(f=1, t=2, l='A? test.'), dict(f=2, t=1, l='ask 198.51.100.2'),
       dict(f=1, t=3, l='A? packetsecrets.test.'), dict(f=3, t=1, l='ask 198.51.100.3'), dict(f=1, t=4, l='A? www.packetsecrets.test.'), dict(f=4, t=1, l='203.0.113.80', hl=1), dict(f=1, t=0, l='203.0.113.80', hl=1)]),
  show="Read it as a ladder. First the resolver checks its list of root servers. Then it asks the root about .test, the .test server about packetsecrets.test, and finally ns1 for the full name. Only ns1 has the answer.")
A("Notice what the root was asked: just test, not the whole name. That's QNAME minimisation. Each server only learns the part of the name it needs, which leaks less about what you browse.",
  dict(k='pkt', head='Who sees which part of the name', hl=[2], fields=[dict(n='ROOT SAW', v=['test.'], w=1), dict(n='.TEST SAW', v=['packetsecrets.test.'], w=1.5), dict(n='NS1 SAW', v=[WWW + '.'], w=1.8)]),
  show="Notice what the root was asked: just “test”, not the whole name. That's QNAME minimisation. Each server only learns the part of the name it needs, which leaks less about what you browse.")
# ---------------- part 3
A("Part three: walk the chain by hand.", dict(k='chapter', n=3, title='Walk the chain<br>by hand', art='globe'))
A("We can do the resolver's job ourselves. Ask each server directly with dig, and switch recursion off, so the server answers only from what it knows.",
  dict(k='big', head='THE TRICK', big='dig @server<br>+norecurse', size=1, sub='ask one server, no searching on our behalf', art='laptop'))
S.append(T("The root. Answer section: empty. Instead, the authority section says: test is handled by n s dot nic dot test. And the additional section adds its address, one nine eight dot fifty one dot one hundred dot two.", 'laptop',
           'dig @198.51.100.1 ' + WWW + ' +norecurse +nocmd +noedns +noquestion +nostats', '03_dig_root.txt', 'ASK THE ROOT', hl=['ANSWER: 0', 'ns.nic.test.', '198.51.100.2'], where=False,
           show="The root. Answer section: empty. Instead, the authority section says: test is handled by ns.nic.test. And the additional section adds its address, 198.51.100.2."))
A("That's a referral: I don't know, ask them. The extra address is called glue. Without it, the resolver would need to look up the dot test server's name before it could ask it anything.",
  dict(k='pkt', head='A referral', hl=[1, 2], fields=[dict(n='ANSWER', v=['(empty)'], w=1), dict(n='AUTHORITY', v=['test. NS', 'ns.nic.test.'], w=1.3), dict(n='ADDITIONAL (GLUE)', v=['ns.nic.test. A', '198.51.100.2'], w=1.5)]),
  show="That's a referral: I don't know, ask them. The extra address is called glue. Without it, the resolver would need to look up the .test server's name before it could ask it anything.")
S.append(T("The dot test server does the same one level down: packet secrets dot test lives on n s one, at one nine eight dot fifty one dot one hundred dot three.", 'laptop',
           'dig @198.51.100.2 ' + WWW + ' +norecurse +nocmd +noedns +noquestion +nostats', '03_dig_tld.txt', 'ASK THE .TEST SERVER', hl=['ANSWER: 0', 'NS      ns1.packetsecrets.test.', '198.51.100.3'], where=False,
           show="The .test server does the same one level down: packetsecrets.test lives on ns1, at 198.51.100.3."))
S.append(T("And n s one finally answers: two oh three dot zero dot one thirteen dot eighty. Look at the flags. A A: authoritative answer. This server owns the zone.", 'laptop',
           'dig @198.51.100.3 ' + WWW + ' +norecurse +nocmd +noedns +noquestion +nostats', '03_dig_ns1.txt', 'ASK NS1', hl=['flags: qr aa;', '203.0.113.80'], where=False,
           show="And ns1 finally answers: 203.0.113.80. Look at the flags. aa: authoritative answer. This server owns the zone."))
A("Compare that with the answer the laptop got from the resolver: flags r d and r a, recursion desired and recursion available, but no A A. The resolver is passing on someone else's answer.",
  dict(k='compare', head='READ THE FLAGS', a=dict(t='FROM THE RESOLVER', lines=['qr rd ra', 'recursion done for you', 'no aa: second-hand']), b=dict(t='FROM NS1', lines=['qr aa', 'authoritative answer', 'straight from the owner']), art='shield'),
  show="Compare that with the answer the laptop got from the resolver: flags rd and ra, recursion desired and available, but no aa. The resolver is passing on someone else's answer.")
# ---------------- part 4
A("Part four: the cache.", dict(k='chapter', n=4, title='The cache', art='server'))
A("Now we ask the exact same question again. Predict: how many packets leave the resolver this time?",
  dict(k='big', head='PREDICT', big='SAME QUESTION,<br>AGAIN', size=1, sub='how many packets leave the resolver?', art='q'))
S.append(T((f"Query time: {ms(Q2)}, down from {ON[Q1]}." if Q1 > Q2 else "Same answer.") + f" And look at the number before I N: {ttlw(T2)}. The first answer said three hundred. {ON[DT].capitalize()} seconds have passed.", 'laptop',
           'dig +nocmd +noedns +noquestion ' + WWW, '04_dig_second.txt', 'THE SECOND LOOKUP', hl=[f'Query time: {Q2} msec', f'{T2}'], where=False,
           show=(f"Query time: {Q2} ms, down from {Q1}." if Q1 > Q2 else "Same answer.") + f" And look at the number before IN: {T2}. The first answer said 300. {ON[DT].capitalize()} seconds have passed."))
S.append(T("The capture on the resolver: one question in, one answer out. Two packets instead of ten. Nothing goes to the root, the dot test server or n s one.", 'resolver',
           "tcpdump -n -t -i eth0 -l 'udp port 53'", '04_tcpdump_resolver.txt', 'CAPTURE: SECOND LOOKUP', hl=['192.0.2.10', '203.0.113.80'], where=False, W=86,
           show="The capture on the resolver: one question in, one answer out. Two packets instead of ten. Nothing goes to the root, the .test server or ns1."))
A("That number is the TTL, time to live, in seconds. The zone owner set three hundred. The resolver keeps the answer and counts down. At zero, it has to ask again.",
  topo('ANSWERED FROM CACHE', [['laptop', 'resolver', 'A?'], ['resolver', 'laptop', 'TTL 292']], hl=['resolver']))
S.append(T(f"One more ask a moment later, answer only: {ttlw(T3)}. Still counting.", 'laptop',
           'dig +noall +answer ' + WWW, '04_dig_answer_only.txt', 'THE COUNTDOWN', hl=[f'{T3}'],
           show=f"One more ask a moment later, answer only: {T3}. Still counting."))
A("This is why a changed DNS record doesn't show up everywhere at once. Every resolver keeps the old answer until its TTL runs out. Engineers lower the TTL days before they move a server.",
  dict(k='big', head='ON THE JOB', big='LOWER THE TTL<br>BEFORE A MOVE', size=1, sub='old answers live until their TTL expires', art='server'))
# ---------------- part 5
A("Part five: two ways to fail.", dict(k='chapter', n=5, title='Two ways<br>to fail', art=dict(k='shield', bad=True)))
S.append(T("First, a typo: four Ws. Status: N X domain. The name does not exist, and n s one says so with authority. The S O A record at the bottom tells resolvers to remember that no for sixty seconds.", 'laptop',
           'dig +nocmd +noedns +noquestion wwww.packetsecrets.test', '05_dig_typo.txt', 'A TYPO', hl=['status: NXDOMAIN', 'SOA'], where=False,
           show="First, a typo: four Ws. Status: NXDOMAIN. The name does not exist, and ns1 says so with authority. The SOA record at the bottom tells resolvers to remember that “no” for 60 seconds."))
A("Now something worse. We stop the DNS server on n s one. Then we ask for shop dot packet secrets dot test, a name nobody has asked for yet. What does the laptop see?",
  dict(k='big', head='BREAK IT', big='NS1 IS<br>DOWN', size=1, sub='then ask for shop.packetsecrets.test', art=dict(k='shield', bad=True)),
  show="Now something worse. We stop the DNS server on ns1. Then we ask for shop.packetsecrets.test, a name nobody has asked for yet. What does the laptop see?")
S.append(T("No answer at all. dig tries three times, five seconds each, then gives up: no servers could be reached. That's misleading. The resolver is fine. It's still waiting on n s one.", 'laptop',
           'dig shop.packetsecrets.test', '05_dig_servfail_default.txt', 'THE LAPTOP WAITS', hl=['timed out', 'no servers could be reached'], where=False,
           show="No answer at all. dig tries three times, five seconds each, then gives up: no servers could be reached. That's misleading. The resolver is fine. It's still waiting on ns1."))
S.append(T(f"Give it more patience, one try with a sixty second timeout, and the real verdict arrives after {w2(round(SF/1000))} seconds: SERVFAIL. Server failure.", 'laptop',
           'dig +nocmd +noedns +noquestion +tries=1 +timeout=60 shop.packetsecrets.test', '05_dig_servfail.txt', 'THE REAL VERDICT', hl=['status: SERVFAIL', f'Query time: {SF} msec'], where=False,
           show=f"Give it more patience, one try with a 60-second timeout, and the real verdict arrives after {round(SF/1000)} seconds: SERVFAIL. Server failure."))
A("One honest note: we set Unbound's discard timeout to zero so it sends that SERVFAIL. With the default, it silently drops a client query that takes this long, and you only ever see the timeout.",
  dict(k='big', head='LAB SETTING', big='discard-timeout: 0', size=1, sub='default Unbound drops slow queries instead of answering', art='server'))
A("On the wire, the resolver keeps retrying n s one and gets nothing back. In the end it gives up and tells the laptop it failed.",
  dict(k='seq', head='The authoritative server is down', hosts=HS, msgs=[dict(f=0, t=1, l='A? shop…'), dict(f=1, t=4, l='A? shop…', drop=1), dict(f=1, t=4, l='retry', drop=1), dict(f=1, t=4, l='retry', drop=1), dict(f=1, t=0, l='SERVFAIL', hl=1)]),
  show="On the wire, the resolver keeps retrying ns1 and gets nothing back. In the end it gives up and tells the laptop it failed.")
S.append(T(f"But www still works. Answer from the cache, TTL {ttlw(TC)}. As long as the countdown runs, the cache hides the outage.", 'laptop',
           'dig +noall +answer ' + WWW, '05_dig_www_cached.txt', 'WWW STILL WORKS', hl=[f'{TC}', '203.0.113.80'],
           show=f"But www still works. Answer from the cache, TTL {TC}. As long as the countdown runs, the cache hides the outage."))
A("Remember the difference. N X domain is a clear answer: that name does not exist. SERVFAIL means nobody could give an answer. One is a typo, the other is a broken server.",
  dict(k='compare', head='NXDOMAIN VS SERVFAIL', a=dict(t='NXDOMAIN', lines=['A real answer', 'The name does not exist', 'Check the spelling']), b=dict(t='SERVFAIL', lines=['No answer possible', 'A server is down or broken', 'Check the authoritative servers']), art='shield'),
  show="Remember the difference. NXDOMAIN is a clear answer: that name does not exist. SERVFAIL means nobody could give an answer. One is a typo, the other is a broken server.")
# ---------------- part 6
A("Part six: what a network engineer checks.", dict(k='chapter', n=6, title='What an engineer<br>checks', art='laptop'))
S.append(T("With a name that resolves, everything else just works. The laptop fetches the page from two oh three dot zero dot one thirteen dot eighty.", 'laptop',
           'curl -sS -m 3 http://' + WWW + '/', '06_curl.txt', 'THE NAME DOES ITS JOB', hl=['203.0.113.80'],
           show="With a name that resolves, everything else just works. The laptop fetches the page from 203.0.113.80."))
S.append(T("For quick checks, dig plus short prints only the address.", 'laptop', 'dig +short ' + WWW, '06_dig_short.txt', 'QUICK CHECK', hl=['203.0.113.80'],
           show="For quick checks, dig +short prints only the address."))
A("When a name fails, an engineer splits the problem in two. Which resolver am I using, and what does it say? Then ask the authoritative server directly with plus no recurse, and look for the A A flag. If the two disagree, it's a cache, so compare the TTLs.",
  dict(k='bullets', head='THE CHECKLIST', items=['Which resolver? (resolv.conf, SERVER line)', 'Status: NOERROR, NXDOMAIN or SERVFAIL?', 'Ask the authoritative server: +norecurse, aa', 'Different answers? Compare the TTLs'], art='laptop'),
  show="When a name fails, an engineer splits the problem in two. Which resolver am I using, and what does it say? Then ask the authoritative server directly with +norecurse, and look for the aa flag. If the two disagree, it's a cache, so compare the TTLs.")
A("The recap. Your laptop asks one resolver. The resolver follows referrals from the root, to the top level domain, to the authoritative server, and caches the answer for its TTL. N X domain means no such name. SERVFAIL means something in the chain is broken.",
  dict(k='bullets', head='RECAP', items=['Laptop → one resolver', 'Root → TLD → authoritative (referrals + glue)', 'Cache for the TTL', 'NXDOMAIN ≠ SERVFAIL'], art='globe'),
  show="The recap. Your laptop asks one resolver. The resolver follows referrals from the root, to the top-level domain, to the authoritative server, and caches the answer for its TTL. NXDOMAIN means no such name. SERVFAIL means something in the chain is broken.")
A("Which resolver does your home network use: your router, your provider, or a public one? Run cat on resolv dot conf, or check your router, and tell me in the comments.",
  dict(k='big', head='YOUR TURN', big='WHO IS YOUR<br>RESOLVER?', size=1, sub='tell me in the comments', art='router'),
  show="Which resolver does your home network use: your router, your provider, or a public one? Check /etc/resolv.conf or your router, and tell me in the comments.")
A("And subscribe to Packet Secrets for a new real lab every couple of days.",
  dict(k='big', head='PACKET SECRETS', big='SUBSCRIBE', sub='a new real lab every couple of days', art='globe'))

def sents(t): return re.split(r'(?<=[.?!])\s+', t.strip())
def split_long(S, lim=175):
    R = []
    for g in S:
        cap = g.get('show', g['say'])
        if len(cap) <= lim: R.append(g); continue
        a = sents(g['say']); b = sents(g['show']) if 'show' in g else None
        assert b is None or len(a) == len(b), g['say']
        tot = len(cap); best = min(range(1, len(a)), key=lambda k: abs(len(' '.join((b or a)[:k])) - tot / 2))
        g1 = dict(g); g2 = dict(g); g1['say'] = ' '.join(a[:best]); g2['say'] = ' '.join(a[best:])
        if b: g1['show'] = ' '.join(b[:best]); g2['show'] = ' '.join(b[best:])
        g1.pop('hold', None); R += [g1, g2]
    return R
S = split_long(split_long(S))
D = dict(channel='packet', title='What Really Happens in a DNS Lookup: Root, TLD, Authoritative (Real Linux Lab)', intro_chapter='Intro', right='REAL LAB',
         speed=0.93, engine=2, seed=4,
         thumb=dict(kicker='REAL LINUX LAB', title='WHO DID IT<br>ASK?', size=160, sub='ONE DNS LOOKUP', art='globe'),
         segments=S)
json.dump(D, open(os.path.join(H, 'script.json'), 'w'), ensure_ascii=False, indent=1)
print(len(S), 'segments', sum(len(s['say'].split()) for s in S), 'words')
