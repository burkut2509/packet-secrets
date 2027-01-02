import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, 'out')
def rd(f):  # whole lines (the engine wraps them)
    L = [l.rstrip().expandtabs(8) for l in open(os.path.join(O, f + '.txt')).read().rstrip('\n').split('\n')]
    while L and L[0] == '': L.pop(0)
    return L
def cmd(f):
    on, c = open(os.path.join(O, f + '.cmd')).read().rstrip('\n').split('|', 1)
    return on, c
NO = [dict(id='laptop', t='laptop', s='192.168.1.10'), dict(id='home', t='home router', s='198.51.100.2'),
      dict(id='isp', t='ISP router', s='203.0.113.1'), dict(id='server', t='web server', s='203.0.113.80')]
def T(say, f, head=None, hl=None, show=None, where=True, hold=0.9, drop=None):
    on, c = cmd(f); out = rd(f) if os.path.getsize(os.path.join(O, f + '.txt')) else []
    if drop: out = [l for l in out if not any(d in l for d in drop)]
    card = dict(k='term', cmd=c, out=out, prompt=on + '$')
    if head: card['head'] = head
    if hl: card['hl'] = hl
    if where: card['where'] = dict(on=on, nodes=NO, link=True)
    s = dict(say=say, card=card, hold=hold)
    if show: s['show'] = show
    return s
TOPO = dict(nodes=[dict(id='laptop', x=190, y=560, label='laptop', sub='192.168.1.10', w=230),
                   dict(id='home', x=640, y=330, label='home router', sub='198.51.100.2', w=250),
                   dict(id='isp', x=1130, y=330, label='ISP router', sub='203.0.113.1', w=250),
                   dict(id='server', x=1600, y=560, label='web server', sub='203.0.113.80', w=250)],
            links=[['laptop', 'home'], ['home', 'isp', 'MTU 1400'], ['isp', 'server']])
def topo(head, pkts, hl=None):
    c = dict(k='topo', head=head, **json.loads(json.dumps(TOPO)), pkts=pkts)
    if hl: c['hl'] = hl
    return c
S = []
A = lambda say, card, **k: S.append(dict(say=say, card=card, **k))
HS = [dict(t='web server', s='203.0.113.80'), dict(t='ISP router', s='next link: 1400'), dict(t='home router', s='198.51.100.2'), dict(t='laptop', s='192.168.1.10')]
BH = rd('12-curl-big-bh')[0].split()
DROPS = rd('14-server-drops')[2].split()[0]
def mss(f): return re.search(r'mss (\d+)', open(os.path.join(O, f + '.txt')).read()).group(1)
M0, M1 = mss('16-syn-mss-before'), mss('18-syn-mss-after')
assert BH[1] == '0' and M0 == '1460' and M1 == '1360', (BH, M0, M1)

# ---------------- intro
A("The website's first page loads instantly. Then you click the photo, and it spins forever. Ping works. Speed tests look fine. Only the big things hang.",
  topo('SMALL OK · BIG HANGS', [['server', 'isp', 'small page'], ['isp', 'home', 'small page'], ['home', 'laptop', 'small page'], ['server', 'isp', 'BIG PHOTO'], ['isp', 'home', 'BIG PHOTO', 'drop']], hl=['home']),
  show="The first page loads instantly. The photo spins forever. Ping works. Only the big things hang.")
A("That pattern has a name: an MTU black hole. It shows up after you switch to fiber with PPPoE, turn on a VPN, or start a tunnel between offices. Today we build one, watch the exact packet that goes missing, and fix it two ways.",
  dict(k='big', head='TODAY', big='THE MTU<br>BLACK HOLE', size=1, sub='small pages work, big downloads hang', art='globe'),
  show="It's called an MTU black hole: after PPPoE, a VPN or a tunnel. We build one, find the missing packet, and fix it two ways.")
A("Everything on screen is real: four Linux network namespaces, a real web server, and documentation addresses for the internet.",
  dict(k='bullets', head='THE LAB', items=['laptop → home router → ISP → web server', 'Linux network namespaces', 'A real web server: tiny page + 300 KB photo', 'Every output is real'], art='laptop'))

# ---------------- part 1
A("Part one: how big can a packet be?", dict(k='chapter', n=1, title='How big can a packet be?', art='router'))
A("Every link has a maximum transmission unit, the biggest IP packet it can carry in one piece. Ethernet and Wi-Fi at home: fifteen hundred bytes. But a PPPoE line adds eight bytes of its own, so it carries only fourteen ninety-two. A VPN adds more.",
  dict(k='bars', head='ONE FULL PACKET · 1500 BYTES', items=[dict(v=20, l='IP header'), dict(v=20, l='TCP header'), dict(v=1460, l='data', hl=True)]),
  show="MTU: the biggest IP packet a link carries in one piece. Ethernet/Wi-Fi: 1500. PPPoE adds 8 bytes → 1492. A VPN adds more.")
S.append(T("Here is our home router. Both sides start at fifteen hundred.", '01-mtu-links', 'HOME ROUTER · BEFORE', hl=['mtu 1500']))
S.append(T("The laptop fetches the small page, fifteen bytes. Then the photo, three hundred thousand bytes. Both arrive in milliseconds.", '03-curl-big', 'THE PHOTO · 1500 LINE', hl=['200', '300000 bytes'],
           show="The small page (15 bytes) and the photo (300,000 bytes) both arrive in milliseconds."))
S.append(T("Now we make the internet side smaller, the way a VPN or tunnel line would be: fourteen hundred bytes. The laptop's own network still says fifteen hundred. It has no idea.", '04-set-mtu', 'THE LINE SHRINKS', hl=['mtu 1400'],
           show="The internet side becomes 1400, like a VPN or tunnel line. The laptop's own network still says 1500. It has no idea."))
A("So what happens to the server's fifteen hundred byte packets when they reach the fourteen hundred link? Pause and guess.",
  dict(k='big', head='PREDICT', big='1500 INTO<br>1400?', size=1, sub='cut in pieces, dropped, or something else?', art='q'))

# ---------------- part 2
A("Part two: the packet that says too big.", dict(k='chapter', n=2, title='The packet that says "too big"', art=dict(k='shield')))
S.append(T("The photo still loads. Same three hundred thousand bytes. So what happened to the big packets?", '06-curl-big-pmtud', 'THE PHOTO · 1400 LINE', hl=['300000 bytes']))
A("Modern systems mark their TCP packets with a flag: don't fragment. A router is not allowed to cut them. So the ISP router drops the first big packet and sends a short message back to the server: too big, the next link takes fourteen hundred.",
  dict(k='seq', head='PATH MTU DISCOVERY', hosts=HS, msgs=[dict(f=0, t=1, l='1500 B · DF'), dict(f=1, t=0, l='ICMP: too big, mtu 1400', hl=1), dict(f=0, t=3, l='1400 B packets · OK')]),
  show="Packets carry 'don't fragment'. The ISP router drops the big one and answers: too big, the next link takes 1400.")
S.append(T("We caught that message on the wire. From the ISP router to the server: unreachable, need to frag, M T U fourteen hundred. It's ICMP, the same protocol as ping.", '05-tcpdump-icmp', 'CAUGHT ON THE WIRE', hl=['need to frag (mtu 1400)'], where=False,
           show="From 203.0.113.1 to the server: unreachable - need to frag (mtu 1400). It's ICMP, the same protocol as ping."))
S.append(T("And the server remembers it. For our address, it now uses fourteen hundred, for the next six hundred seconds. This is path M T U discovery, and it happens thousands of times a day without anyone noticing.", '07-server-route', "THE SERVER LEARNED", hl=['mtu 1400', 'expires 599sec'],
           show="The server now uses 1400 for our address, for ~600 seconds. Path MTU discovery, invisible when it works."))
A("It works because one small ICMP message gets through. Now imagine a server admin who read that ICMP is dangerous and blocked all of it.",
  dict(k='big', head='THE TURN', big='WHAT IF ICMP<br>IS BLOCKED?', size=1, sub='"ping is dangerous, block it all"', art=dict(k='shield', bad=True)))

# ---------------- part 3
A("Part three: the black hole.", dict(k='chapter', n=3, title='The black hole', art=dict(k='shield', bad=True)))
S.append(T("One rule on the server: drop every ICMP packet. It prints nothing. It looks harmless.", '10-block-icmp', 'THE SERVER FIREWALL', hl=['-j DROP']))
S.append(T("The small page still works, because it fits in one small packet.", '11-curl-small-bh', 'SMALL PAGE', hl=['15 bytes']))
S.append(T("The photo: status two hundred, zero bytes, and curl gives up after six seconds. The connection opened, the headers arrived, and then nothing. In a browser, that's the spinner that never stops.", '12-curl-big-bh', 'THE PHOTO', hl=['0 bytes', BH[3]],
           show="Status 200, 0 bytes, gave up after " + BH[3] + ". Connected, headers arrived, then nothing: the endless spinner."))
A("Here's the loop. The server sends a full size packet. The ISP router drops it and warns the server. The firewall drops the warning. So the server waits, sends the same packet again, and the same thing happens. Forever.",
  dict(k='seq', head='THE BLACK HOLE', hosts=HS, msgs=[dict(f=0, t=1, l='1500 B · DF', drop=1), dict(f=1, t=0, l='ICMP: too big', drop=1, hl=1), dict(f=0, t=1, l='1500 B again', drop=1), dict(f=1, t=0, l='ICMP: too big', drop=1, hl=1)]),
  show="Server sends 1500 → dropped. Warning sent → firewall drops it. Server retries the same packet. Forever.")
S.append(T("The proof is on the server itself. tcpdump sees the warnings arrive: need to frag, M T U fourteen hundred. They reach the machine.", '13-tcpdump-server-icmp', 'THE WARNINGS ARRIVE', hl=['need to frag (mtu 1400)'], where=False,
           show="tcpdump on the server sees every warning arrive: need to frag (mtu 1400)."))
S.append(T("And the firewall counter shows where they went: " + DROPS + " packets dropped. Protocol one is ICMP.", '14-server-drops', 'WHERE THEY WENT', hl=['DROP'], where=False))
S.append(T("So the server never learns. No M T U in its route, just fifteen hundred, again and again.", '15-server-route-bh', 'NOTHING LEARNED', hl=['cache']))
A("Pings are tiny, and a speed test server that lets ICMP through works perfectly. Only servers that drop the warning break. That's why this bug looks like one slow website, not a broken network.",
  topo('WHY IT HIDES', [['laptop', 'isp', 'ping 84 B'], ['isp', 'laptop', 'reply'], ['server', 'isp', '1500 B', 'drop']], hl=['isp']),
  show="Pings are tiny. Speed test servers that allow ICMP work fine. Only this server breaks: it looks like one slow website.")

# ---------------- part 4
A("Part four: fix it from our side.", dict(k='chapter', n=4, title='Fix it from our side', art='router'))
A("We can't change someone else's server. But we can change one thing: the promise our laptop makes when it connects.",
  dict(k='big', head='THE IDEA', big='CHANGE THE<br>PROMISE', size=1, sub='not their server, our handshake', art='laptop'))
S.append(T("Every TCP connection starts with a SYN packet, and inside it is the maximum segment size: the biggest chunk of data I can receive. The laptop sees fifteen hundred on its own link, so it says fourteen sixty.", '16-syn-mss-before', 'THE SYN · BEFORE', hl=['mss ' + M0], where=False,
           show="The SYN carries the MSS: the biggest data chunk I can receive. Laptop sees 1500, so it says " + M0 + "."))
S.append(T("So on the home router we add one rule: MSS clamping. For every SYN going through, lower the MSS to fit the real outgoing link.", '17-clamp', 'MSS CLAMPING', hl=['--clamp-mss-to-pmtu'],
           show="One rule on the home router: rewrite the MSS in every SYN to fit the real outgoing link."))
S.append(T("Same laptop, same request. The SYN that reaches the server now says thirteen sixty. Fourteen hundred, minus twenty bytes of IP and twenty of TCP.", '18-syn-mss-after', 'THE SYN · AFTER', hl=['mss ' + M1], where=False,
           show="Now the server sees mss " + M1 + ": 1400 minus 20 bytes IP minus 20 bytes TCP."))
A("The server never sends anything too big, so it never needs the warning it can't hear.",
  dict(k='seq', head='WITH MSS CLAMPING', hosts=HS, msgs=[dict(f=3, t=2, l='SYN · mss 1460'), dict(f=2, t=0, l='SYN · mss 1360', hl=1), dict(f=0, t=3, l='1400 B packets · OK')]),
  show="The server never sends anything too big, so it never needs the warning it can't hear.")
S.append(T("The server's firewall is still broken, and the photo arrives anyway. Three hundred thousand bytes.", '19-curl-big-clamp', 'THE PHOTO · CLAMPED', hl=['300000 bytes']))
S.append(T("The counter shows the rule at work: four SYN packets rewritten. This is why almost every PPPoE router has MSS clamping on by default.", '20-clamp-counter', 'THE RULE AT WORK', hl=['TCPMSS clamp to PMTU'], where=False))
A("And the real fix belongs on the server. Let through one kind of ICMP: type three, code four, fragmentation needed.",
  dict(k='compare', head='TWO FIXES', a=dict(t='OUR ROUTER', lines=['MSS clamping', 'only fixes TCP']), b=dict(t='THEIR SERVER', lines=['allow ICMP type 3 code 4', 'fixes everything']), art=dict(k='shield')),
  show="The real fix belongs on the server: allow ICMP type 3 code 4, fragmentation needed.")
S.append(T("One rule, inserted above the drop.", '21-allow-fragneeded', 'THE SERVER FIX', hl=['fragmentation-needed']))
S.append(T("Clamping is off again. The photo still loads.", '22-curl-big-allowed', 'NO CLAMPING · PHOTO', hl=['300000 bytes']))
S.append(T("Because now the server can hear the warning: fourteen hundred, learned for six hundred seconds.", '23-server-route-ok', 'THE SERVER HEARS', hl=['mtu 1400'],
           show="Because now the server hears the warning: mtu 1400, learned for ~600 seconds."))
S.append(T("The counters tell the story: eleven warnings accepted, the rest of ICMP still dropped. You can block ping and still keep path M T U discovery alive.", '24-server-input', 'BOTH RULES', hl=['icmptype 3 code 4'], where=False,
           show="11 warnings accepted, other ICMP still dropped. Block ping if you want, keep type 3 code 4."))

# ---------------- part 5
A("Part five: what a network engineer checks.", dict(k='chapter', n=5, title='What a network engineer checks', art='laptop'))
S.append(T("Find the path M T U with don't fragment pings. A full size ping, fourteen seventy two bytes plus twenty eight of headers, is fifteen hundred. The home router answers: frag needed, M T U fourteen hundred.", '25-ping-df', 'TEST 1 · 1472 + 28 = 1500', hl=['Frag needed and DF set (mtu = 1400)'],
           show="ping -M do: 1472 + 28 bytes of headers = 1500. The home router answers: Frag needed, mtu = 1400."))
S.append(T("Thirteen seventy two plus twenty eight is exactly fourteen hundred. It goes through.", '26-ping-fit', 'TEST 2 · 1372 + 28 = 1400', hl=['1372(1400)', '0% packet loss']))
S.append(T("One byte more, and it fails. That's your path M T U: fourteen hundred.", '27-ping-over', 'TEST 3 · ONE BYTE MORE', hl=['1373(1401)', 'Frag needed']))
S.append(T("And a last clue. The server doesn't answer ping at all. When a site blocks ping and big downloads hang, suspect a black hole first.", '28-ping-server', 'CLUE', hl=['100% packet loss'],
           show="The server doesn't answer ping at all. Blocked ping + hanging downloads: suspect a black hole first."))
A("So the checklist: small works but big hangs. Don't fragment pings to find the path M T U. MSS clamping on your router. And never block ICMP type three, code four.",
  dict(k='bullets', head='THE CHECKLIST', items=['Small works, big hangs?', 'ping -M do -s 1472 … then smaller', 'MSS clamping on the router', 'Never drop ICMP type 3 code 4'], art='laptop'))

# ---------------- outro
A("Recap. Links have different maximum sizes. Servers learn the smallest one from a tiny ICMP message. Block that message, and full size packets fall into a hole, while everything small keeps working.",
  topo('RECAP', [['server', 'isp', '1500 B'], ['isp', 'server', 'ICMP too big'], ['server', 'isp', '1400 B'], ['isp', 'home', '1400 B'], ['home', 'laptop', '1400 B']], hl=['isp']),
  show="Recap: links have different sizes. Servers learn the smallest from one ICMP message. Block it, and big packets vanish.")
A("Question for the comments: have you ever had a VPN or a new fiber line where some sites just wouldn't load? What was the M T U?",
  dict(k='big', head='YOUR TURN', big='EVER HAD<br>THIS BUG?', size=1, sub='VPN, fiber, tunnel? tell me the MTU', art='q'))
A("If this lab helped, subscribe. Every episode is a real network you can rebuild yourself.",
  dict(k='big', head='PACKET SECRETS', big='SUBSCRIBE', size=1, sub='real Linux labs, real output', art='globe'))

SC = dict(channel='packet', title="MTU Black Hole: Why Big Downloads Hang on VPN and PPPoE (Real Linux Lab)", intro_chapter='Intro', right='REAL LAB',
          speed=0.93, engine=2, seed=6,
          thumb=dict(kicker='REAL LINUX LAB', title='PING WORKS.<br>PHOTO HANGS.', size=125, sub='ONE BLOCKED PACKET', art=dict(k='shield', bad=True)),
          segments=S)
json.dump(SC, open(os.path.join(H, 'script.json'), 'w'), ensure_ascii=False, indent=1)
print(len(S), 'segments', sum(len(s['say'].split()) for s in S), 'words')
