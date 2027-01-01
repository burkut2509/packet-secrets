import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, 'out')
def rd(f, W=80):
    L = []
    for l in open(os.path.join(O, f + '.txt')).read().rstrip('\n').split('\n'):
        l = l.rstrip().expandtabs(8)
        while len(l) > W: L.append(l[:W]); l = l[W:]
        L.append(l)
    while L and L[0] == '': L.pop(0)
    return L
def cmd(f):
    on, c = open(os.path.join(O, f + '.cmd')).read().rstrip('\n').split('|', 1)
    return on, c
NO = [dict(id='laptop', t='laptop', s='198.51.100.10'), dict(id='ispa', t='ISP A', s='AS 64500'),
      dict(id='ispc', t='ISP C', s='AS 64502'), dict(id='ispb', t='ISP B', s='AS 64501'), dict(id='srv', t='web server', s='203.0.113.80')]
def T(say, f, head=None, hl=None, show=None, where=True, hold=0.9, W=84):
    on, c = cmd(f); out = rd(f, W) if os.path.getsize(os.path.join(O, f + '.txt')) else []
    card = dict(k='term', cmd=c, out=out, prompt=on + '$')
    if head: card['head'] = head
    if hl: card['hl'] = hl
    if where and max(map(len, out + [c + '      '])) <= 62: card['where'] = dict(on=on, nodes=NO)
    s = dict(say=say, card=card, hold=hold)
    if show: s['show'] = show
    return s
TOPO = dict(nodes=[dict(id='laptop', x=150, y=360, label='laptop', sub='198.51.100.10', w=250),
                   dict(id='ispa', x=540, y=360, label='ISP A', sub='AS 64500', w=220),
                   dict(id='ispb', x=1150, y=150, label='ISP B', sub='AS 64501', w=220),
                   dict(id='ispc', x=1150, y=580, label='ISP C', sub='AS 64502', w=220),
                   dict(id='srv', x=1600, y=150, label='web server', sub='203.0.113.80', w=260)],
            links=[['laptop', 'ispa'], ['ispa', 'ispb', 'direct'], ['ispa', 'ispc'], ['ispc', 'ispb'], ['ispb', 'srv']])
def topo(head, pkts, hl=None, cut=False, sub=None):
    c = dict(k='topo', head=head, **json.loads(json.dumps(TOPO)), pkts=pkts)
    if hl: c['hl'] = hl
    if cut: c['links'][1][2] = 'CUT'
    if sub:
        for n in c['nodes']:
            if n['id'] in sub: n['sub'] = sub[n['id']]
    return c
S = []
A = lambda say, card, **k: S.append(dict(say=say, card=card, **k))
HS = [dict(t='ISP A', s='AS 64500'), dict(t='ISP B', s='AS 64501'), dict(t='ISP C', s='AS 64502')]
GAP = float(open(os.path.join(O, '12-gap.txt')).read())
LOSS = re.search(r'(\d+)% packet loss', open(os.path.join(O, '12-ping-cut.txt')).read()).group(1)
FRR = open(os.path.join(O, 'frr-version.txt')).read().split()[1]

# ---------------- intro
A("Your laptop is on one internet provider. The website is on another. Nobody ever typed a route between them. So how does your provider know where that server is?",
  topo('TWO PROVIDERS, ONE PING', [['laptop', 'ispa', 'PING'], ['ispa', 'ispb', '?'], ['ispb', 'srv', '?']], hl=['ispa', 'ispb']))
A("The answer is BGP, the protocol networks use to tell each other what they can reach. And in this lab, a third network will quietly steal that traffic, and our first fix will not work.",
  dict(k='big', head='TODAY', big='BGP', size=1, sub='how separate networks find each other, and how they get fooled', art='globe'))
A("Everything on screen is real: Linux network namespaces running FRRouting, the open source routing suite, version " + FRR + ". Addresses and network numbers are from the ranges reserved for documentation.",
  dict(k='bullets', head='THE LAB', items=['Three ISPs, one laptop, one web server', 'FRRouting ' + FRR + ' (zebra + bgpd)', 'Documentation IPs and AS numbers', 'Every output is real'], art='laptop'),
  show="Real lab: Linux namespaces, FRRouting " + FRR + ", documentation addresses.")

# ---------------- part 1
A("Part one: three networks.", dict(k='chapter', n=1, title='Three networks', art='globe'))
A("On the internet, each independent network is an autonomous system, with its own number. ISP A, AS sixty-four thousand five hundred, serves our laptop. ISP B, AS sixty-four thousand five hundred one, hosts the web server.",
  topo('AUTONOMOUS SYSTEMS', [['laptop', 'ispa', 'PING']], hl=['ispa', 'ispb']), show="ISP A = AS 64500 serves the laptop. ISP B = AS 64501 hosts the web server.")
A("ISP C is a third network, connected to both. So there are two ways from A to B: the direct cable, or the long way through C.",
  topo('TWO WAYS FROM A TO B', [['ispa', 'ispb', 'direct'], ['ispa', 'ispc', 'long way'], ['ispc', 'ispb', 'long way']], hl=['ispc']))
A("All cables are plugged in and every router has its addresses. Guess first: can the laptop reach the web server?",
  dict(k='big', head='GUESS FIRST', big='CAN IT<br>REACH B?', size=1, sub='cables up · addresses set · no routing yet', art='laptop'))
S.append(T("No. The answer comes from one nine eight dot fifty-one dot one hundred dot one. That's ISP A's own router, saying destination net unreachable.", '01-ping-before', 'THE PROBLEM',
           hl=['Destination Net Unreachable', '100% packet loss'], show="No. 198.51.100.1, ISP A's own router, answers: Destination Net Unreachable."))
S.append(T("Here's why. ISP A's routing table only knows the networks on its own cables. Nothing about two oh three dot zero dot one one three.", '02-route-before', "ISP A'S ROUTING TABLE",
           hl=['198.51.100.0/24'], show="ISP A only knows its own cables. Nothing about 203.0.113.0/24."))
A("Inside one company you could type routes by hand. Between companies, nobody does that. Each network announces its own address blocks to its neighbors, and they pass the news on.",
  dict(k='compare', head='WHO TELLS ISP A ABOUT ISP B?', a=dict(t='STATIC ROUTES', lines=['Typed by hand', 'Breaks when anything changes']), b=dict(t='BGP', lines=['Neighbors announce blocks', 'News is passed on']), art='router'))

# ---------------- part 2
A("Part two: turning on BGP.", dict(k='chapter', n=2, title='Turning on BGP', art='router'))
S.append(T("This is ISP A's whole BGP config. Our AS number, two neighbors with their AS numbers, and one network we announce: our own block, where the laptop lives.", '00-config', 'ISP A · BGPD.CONF',
           hl=['router bgp 64500', 'remote-as 64501', 'remote-as 64502', 'network 198.51.100.0/24'], where=False))
A("Each pair of routers opens a TCP session on port one seven nine, says who it is, and then sends updates: here are the blocks I can reach, and the list of networks you'd pass through.",
  dict(k='seq', head='A BGP SESSION', hosts=HS[:2], msgs=[dict(f=0, t=1, l='OPEN · AS 64500'), dict(f=1, t=0, l='OPEN · AS 64501'), dict(f=0, t=1, l='UPDATE 198.51.100.0/24'), dict(f=1, t=0, l='UPDATE 203.0.113.0/24', hl=1)]),
  show="TCP port 179: OPEN, then UPDATE messages with the blocks each side can reach.")
A("Both sides start BGP. Predict: does the ping work now?",
  dict(k='big', head='PREDICT', big='PING<br>NOW?', size=1, sub='BGP running on all three ISPs', art='q'))
S.append(T("First real failure. Both sessions are up, but instead of a number of routes we see policy. Zero routes received, zero sent.", '03-summary-policy', 'SESSIONS UP, NO ROUTES',
           hl=['(Policy)'], show="Both sessions up, but State/PfxRcd says (Policy): nothing received, nothing sent."))
S.append(T("So the ping still fails.", '04-ping-policy', 'STILL BROKEN', hl=['Destination Net Unreachable']))
A("This is on purpose. FRRouting follows RFC eighty-two twelve: with a neighbor in another AS, nothing is accepted or sent until you write a policy. Announcing by accident is how outages start.",
  dict(k='seq', head='NO POLICY, NO ROUTES', hosts=HS[:2], msgs=[dict(f=0, t=1, l='OPEN'), dict(f=1, t=0, l='OPEN'), dict(f=1, t=0, l='203.0.113.0/24', drop=1), dict(f=0, t=1, l='198.51.100.0/24', drop=1, hl=1)]),
  show="RFC 8212: no accept or send policy on an external neighbor, no routes.")
S.append(T("The fix: a route map called ALLOW that permits everything, applied in and out on every neighbor. In a real network this is where your filters go. We start simple, and we'll pay for that later.", '05b-config-fix', 'THE FIX: A POLICY', hl=['route-map ALLOW'], where=False, show="The fix: a route map ALLOW that permits everything, in and out on every neighbor."))
S.append(T("Now each neighbor sent us one route and we sent two.", '06-summary', 'ROUTES FLOWING', hl=['64501', '64502']))

# ---------------- part 3
A("Part three: reading the BGP table.", dict(k='chapter', n=3, title='Reading the BGP table', art='server'))
S.append(T("This is the BGP table on ISP A. Two paths to the web server's block. One says sixty-four five oh one: straight to B. The other says sixty-four five oh two, then sixty-four five oh one: through C, then B.", '07-table', 'TWO PATHS, ONE BEST',
           hl=['64501 i', '64502 64501 i'], show="Path 64501: straight to B. Path 64502 64501: through C, then B."))
A("That path column is the AS path, the list of networks a packet would cross. The star and arrow mark the best one. Here it wins because its AS path is shorter: one network instead of two.",
  dict(k='pkt', head='ONE LINE OF THE TABLE', hl=[3], fields=[dict(n='*>', v=['valid, best'], w=0.9), dict(n='NETWORK', v=['203.0.113.0/24'], w=1.4), dict(n='NEXT HOP', v=['192.0.2.2', 'ISP B'], w=1.2), dict(n='AS PATH', v=['64501', '1 network'], w=1.2)]))
A("The AS path also stops loops: a router that sees its own AS number in a path throws that path away.",
  dict(k='seq', head='LOOP CHECK', hosts=HS, msgs=[dict(f=0, t=1, l='203… via 64500'), dict(f=1, t=2, l='via 64501 64500'), dict(f=2, t=0, l='64502 64501 64500', drop=1, hl=1)]),
  show="A router that sees its own AS number in the path rejects it.")
S.append(T("And now the ping works.", '08-ping-after', 'IT WORKS', hl=['0% packet loss']))
S.append(T("Traceroute shows the path the table picked: ISP A, then ISP B at one nine two dot zero dot two dot two, then the server.", '09-trace', 'THE PATH', hl=['192.0.2.2'],
           show="Traceroute: ISP A, then ISP B (192.0.2.2), then the server."))
S.append(T("And the web page loads.", '10-curl', 'THE PAGE', hl=['hello from ISP B']))
S.append(T("BGP chose the route, then installed it into the normal routing table. The B means it came from BGP.", '11-route', 'INTO THE ROUTING TABLE', hl=['B>*', 'via 192.0.2.2']))

# ---------------- part 4
A("Part four: cut the cable.", dict(k='chapter', n=4, title='Cut the cable', art=dict(k='shield', bad=True)))
A("A ping runs five times a second while we pull the direct cable between A and B. Predict: how many pings get lost?",
  topo('CUT THE DIRECT LINK', [['laptop', 'ispa', 'PING'], ['ispa', 'ispb', 'PING', 'drop']], cut=True, hl=['ispa', 'ispb']))
S.append(T("The best path is gone. The long way through C takes over: sixty-four five oh two, sixty-four five oh one.", '13-table-cut', 'THE BACKUP PATH', hl=['64502 64501 i'],
           show="The long way through C takes over: 64502 64501."))
S.append(T("Traceroute agrees: ISP A, ISP C, ISP B, server. One hop longer.", '14-trace-cut', 'THE LONG WAY', hl=['192.0.2.6', '192.0.2.10']))
S.append(T("And the ping: " + LOSS + " percent loss. Not one reply missing.", '12-ping-cut', 'HOW MANY LOST?', hl=[LOSS + '% packet loss'], show=LOSS + "% packet loss. Not one reply missing."))
A("That's fast because the cable really went down, so the router dropped that session at once. If the link had stayed up but the neighbor went silent, BGP waits for the hold timer: nine seconds in this lab, three minutes with FRRouting's defaults.",
  dict(k='bars', head='HOW LONG UNTIL BGP NOTICES?', items=[dict(v=0, l='cable down: at once', hl=True), dict(v=9, l='silent neighbor, lab: 9 s'), dict(v=180, l='silent neighbor, default: 180 s')]))
S.append(T("We plug the cable back in, and the direct session comes back.", '14b-summary-back', 'BACK TO NORMAL', hl=['64501']))

# ---------------- part 5
A("Part five: the hijack.", dict(k='chapter', n=5, title='The hijack', art=dict(k='shield', bad=True)))
S.append(T("Now ISP C makes a mistake. A static route to nowhere, and it starts announcing two oh three dot zero dot one one three dot zero slash twenty-five. That's half of ISP B's block, the half where our web server lives.", '15b-config-leak', "ISP C ANNOUNCES B'S HALF", hl=['203.0.113.0/25'],
           show="ISP C announces 203.0.113.0/25: half of ISP B's block, the half with the web server."))
S.append(T("ISP A now has a slash twenty-four from B, and a slash twenty-five from C. Which one wins for the web server?", '16-table-leak', 'TWO ANSWERS', hl=['203.0.113.0/25', '64502 i'],
           show="A /24 from B and a /25 from C. Which one wins?"))
A("The more specific one always wins. A slash twenty-five is smaller, so it beats the slash twenty-four, no matter how short or long the AS path is.",
  dict(k='bars', head='LONGEST PREFIX WINS', items=[dict(v=24, l='/24 from ISP B (real)'), dict(v=25, l='/25 from ISP C (wrong)', hl=True)]))
S.append(T("Traceroute: after ISP A, nothing. ISP C swallows the packets.", '17-trace-leak', 'INTO A BLACK HOLE', hl=['*']))
S.append(T("And the page never loads.", '18-curl-leak', 'THE SITE IS DOWN', hl=['curl: no answer (timeout)']))
A("This really happens. In two thousand eight, a more specific announcement from one provider pulled YouTube's traffic worldwide into a black hole for about two hours.",
  topo('HIJACKED', [['laptop', 'ispa', 'GET /'], ['ispa', 'ispc', 'GET /', 'drop']], hl=['ispc'], sub={'ispc': 'announces /25'}),
  show="2008: a more specific announcement pulled YouTube's traffic into a black hole for about two hours.")

# ---------------- part 6
A("Part six: two fixes.", dict(k='chapter', n=6, title='Two fixes', art='shield'))
S.append(T("Fix one, on ISP A: from C, never accept anything longer than a slash twenty-four.", '22-prefix-list', 'FIX ONE, ON ISP A', hl=['deny 0.0.0.0/0 ge 25'],
           show="Fix one on ISP A: from C, deny anything longer than /24."))
S.append(T("Predict: the page loads now? It doesn't. Still no answer.", '21-curl-fixed', 'STILL DOWN', hl=['curl: no answer (timeout)']))
S.append(T("Look at the table. The slash twenty-five is still there, now with path sixty-four five oh one, sixty-four five oh two. It comes from B.", '20-table-filtered', 'THE LEAK CAME BACK', hl=['64501 64502 i'],
           show="The /25 is back, now via path 64501 64502: ISP B passed it on."))
S.append(T("ISP B itself believed C. It accepted a piece of its own network from someone else, and passed it on to A.", '23-route-b', 'ISP B BELIEVED C', hl=['64502', 'best']))
S.append(T("Traceroute shows it: the packet reaches B, B hands it to C, and C drops it.", '21t-trace-filtered', 'A TO B TO NOWHERE', hl=['192.0.2.2', '*']))
A("That's how leaks spread: every network that accepts a bad route hands it to its own neighbors.",
  dict(k='seq', head='HOW A LEAK SPREADS', hosts=HS, msgs=[dict(f=2, t=1, l='203.0.113.0/25'), dict(f=1, t=0, l='203.0.113.0/25'), dict(f=0, t=1, l='GET /'), dict(f=1, t=2, l='GET /'), dict(f=2, t=2, l='drop', drop=1, hl=1)]))
S.append(T("Fix two, on ISP B, the owner: never accept any part of two oh three dot zero dot one one three dot zero slash twenty-four from anyone else.", '24b-config-b', 'FIX TWO, ON ISP B', hl=['deny 203.0.113.0/24 le 32'], where=False,
           show="Fix two on ISP B: never accept any part of 203.0.113.0/24 from a neighbor."))
S.append(T("Now the slash twenty-five is gone from ISP A's table. Only the real block is left, with both paths.", '25-table-fixed', 'CLEAN TABLE', hl=['203.0.113.0/24']))
S.append(T("Traceroute goes straight to B again.", '26-trace-fixed', 'BACK ON THE RIGHT PATH', hl=['192.0.2.2']))
S.append(T("And the page loads.", '27-curl-ok', 'FIXED', hl=['hello from ISP B']))

# ---------------- engineer + recap
A("What a network engineer checks.", dict(k='chapter', n=7, title='What an engineer checks', art='laptop'))
A("First, show bgp summary: is every session up, and how many prefixes each neighbor sends. A zero, or policy, means a session that is up but useless.",
  dict(k='bullets', head='THE CHECKLIST', items=['show bgp summary → sessions up? how many prefixes?'], art='laptop'))
A("Then show ip bgp for the block you care about: which paths exist, which is best, and does the AS path make sense. Then traceroute, to see where packets really go.",
  dict(k='bullets', head='THE CHECKLIST', items=['show bgp summary → sessions up? how many prefixes?', 'show ip bgp → best path? AS path sensible?', 'traceroute → same path as the table?'], art='laptop'))
A("And filters on every neighbor, both directions: what you accept, and what you send. Real networks also check announcements against RPKI, signed records that say which AS may announce which block.",
  dict(k='bullets', head='THE CHECKLIST', items=['show bgp summary → sessions up? how many prefixes?', 'show ip bgp → best path? AS path sensible?', 'traceroute → same path as the table?', 'filters in and out on every neighbor', 'RPKI: who may announce which block'], art='shield'),
  show="Filters in and out on every neighbor. RPKI: signed records of who may announce which block.")
A("Recap. Networks announce their address blocks with BGP. Each route carries an AS path, and the shortest path is usually preferred. When a cable dies, the backup path takes over.",
  topo('RECAP', [['laptop', 'ispa', 'PING'], ['ispa', 'ispb', 'PING'], ['ispb', 'srv', 'PING']], hl=['ispa', 'ispb']))
A("But a more specific route always wins, so one wrong announcement can pull traffic away. The fix is filtering, and the owner of a block has to filter too.",
  dict(k='compare', head='RECAP', a=dict(t='WHAT WENT WRONG', lines=['No policy: no routes', 'A /25 beat the /24']), b=dict(t='WHAT FIXED IT', lines=['A route map', 'Filters on A and on B']), art='shield'))
A("Question for the comments: should every network be forced to check routes against RPKI, even if some smaller providers can't keep up?",
  dict(k='big', head='YOUR TURN', big='FORCE RPKI<br>FOR ALL?', size=1, sub='tell me in the comments', art='q'))
A("If this lab helped, subscribe. Every episode is a real network you can rebuild yourself.",
  dict(k='big', head='PACKET SECRETS', big='SUBSCRIBE', size=1, sub='real Linux labs, real output', art='globe'))

for s_ in S:  # say "A-S" so the voice spells it (not the word "as"); captions keep "AS"
    if re.search(r'\bAS\b', s_['say']):
        s_.setdefault('show', s_['say']); s_['say'] = re.sub(r'\bAS\b', 'A-S', s_['say'])
SC = dict(channel='packet', title="BGP Explained: How Internet Providers Find Each Other (Real Linux Lab)", intro_chapter='Intro', right='REAL LAB',
          speed=0.93, engine=2, seed=5,
          thumb=dict(kicker='REAL LINUX LAB', title='ONE /25<br>STOLE IT', size=140, sub='A REAL BGP HIJACK', art=dict(k='shield', bad=True)),
          segments=S)
json.dump(SC, open(os.path.join(H, 'script.json'), 'w'), ensure_ascii=False, indent=1)
print(len(S), 'segments', sum(len(s['say'].split()) for s in S), 'words')
