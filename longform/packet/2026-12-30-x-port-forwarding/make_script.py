import json, os
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, 'out')
def rd(f, W=80):
    L = []
    for l in open(os.path.join(O, f)).read().rstrip('\n').split('\n'):
        l = l.rstrip()
        # whole lines: engine v2 (scenes.js wrapL) wraps long ones at spaces since 2027-01-01
        L.append(l)
    return L
NO = [dict(id='laptop', t='laptop', s='192.168.1.10'), dict(id='pi', t='home server (pi)', s='192.168.1.20'),
      dict(id='router', t='home router', s='203.0.113.2'), dict(id='phone', t="friend's phone", s='198.51.100.25'),
      dict(id='scanner', t='internet scanner', s='192.0.2.66')]
def T(say, on, cmd, f, head, hl=None, show=None, where=True, hold=1.0, W=80):
    out = rd(f, W); c = dict(k='term', cmd=cmd, out=out, prompt=on + '$', head=head)
    if hl: c['hl'] = hl
    if where and max(map(len, out + [cmd + '      '])) <= 78: c['where'] = dict(on=on, nodes=NO)
    s = dict(say=say, card=c, hold=hold)
    if show: s['show'] = show
    return s
TOPO = dict(nodes=[dict(id='laptop', x=230, y=170, label='your laptop', sub='192.168.1.10', w=290),
                   dict(id='pi', x=230, y=520, label='home server (pi)', sub='192.168.1.20', w=340),
                   dict(id='router', x=820, y=340, label='home router', sub='203.0.113.2', w=340),
                   dict(id='phone', x=1460, y=170, label="friend's phone", sub='198.51.100.25', w=320),
                   dict(id='scan', x=1460, y=520, label='a scanner', sub='192.0.2.66', w=300)],
            links=[['laptop', 'router'], ['pi', 'router'], ['router', 'phone', 'internet'], ['router', 'scan', 'internet']])
def topo(head, pkts, hl=None):
    c = dict(k='topo', head=head, **json.loads(json.dumps(TOPO)), pkts=pkts)
    if hl: c['hl'] = hl
    return c
HS = [dict(t="Friend's phone", s='198.51.100.25'), dict(t='Home router', s='203.0.113.2'), dict(t='Pi', s='192.168.1.20')]
S = []
A = lambda say, card, **k: S.append(dict(say=say, card=card, **k))

# ---------------- intro
A("Your photo server works perfectly at home. Your friend types your address on her phone, and gets nothing. Why?",
  dict(k='title', kicker='PACKET SECRETS · LAB', title='Port<br>Forwarding', sub='reach a server inside your home, and what it exposes', art='globe'))
A("Today we open a door from the internet into a home network, watch it fail twice, fix it, and then see who else walks through it.",
  dict(k='bullets', head='TODAY', items=["Why the internet can't see inside", 'Forward a port (and break it)', 'Watch the address get rewritten', 'Who else can now reach you'], art='router'))
A("Everything on screen comes from a real Linux lab. No simulator, and no output typed by hand.",
  dict(k='big', head='RULE', big='REAL OUTPUT<br>ONLY', size=1, sub='Linux network namespaces · iptables · conntrack · tcpdump', art='laptop'))
# ---------------- part 1
A("Part one: the house.", dict(k='chapter', n=1, title='The house', art='router'))
A("A laptop and a small home server, think Raspberry Pi with a photo gallery, sit behind a normal home router. Out on the internet: your friend's phone, and a stranger running a scanner.",
  topo('THE HOUSE', [['laptop', 'router', 'GET'], ['router', 'pi', 'GET']], hl=['pi']))
A("The router does what every home router does: NAT for the whole house, and a firewall that drops anything coming in that nobody inside asked for.",
  dict(k='compare', head='A NORMAL HOME ROUTER', a=dict(t='ALLOWED', lines=['House → internet (NAT)', 'Replies to those requests']), b=dict(t='DROPPED', lines=['New connections from outside']), art='shield'))
S.append(T("Inside the house everything works. The laptop asks for pi dot home, and the gallery answers.", 'laptop',
           'curl -sS -m 3 http://pi.home/', '01_laptop_curl.txt', 'INSIDE: IT WORKS', hl=['pi photo gallery'],
           show="Inside the house everything works. The laptop asks for pi.home, and the gallery answers."))
S.append(T("On the internet side, the router has exactly one public address: two oh three, dot zero, dot one thirteen, dot two.", 'router',
           'ip -4 addr show wan0', '01_router_wan.txt', 'ONE PUBLIC ADDRESS', hl=['inet 203.0.113.2/24'],
           show="On the internet side, the router has exactly one public address: 203.0.113.2."))
# ---------------- part 2
A("Part two: why the outside can't get in.", dict(k='chapter', n=2, title="Why the outside<br>can't get in", art='globe'))
A("Your friend first tries the Pi's own address, one nine two dot one six eight dot one dot twenty. Guess before we run it: slow timeout, or instant failure?",
  dict(k='big', head='GUESS FIRST', big='TIMEOUT OR<br>INSTANT FAIL?', size=1, sub="phone → 192.168.1.20", art='phone'),
  show="Your friend first tries the Pi's own address, 192.168.1.20. Guess before we run it: slow timeout, or instant failure?")
S.append(T("Instant. Zero milliseconds. Couldn't connect.", 'phone', 'curl -sS -m 3 http://192.168.1.20/', '01_phone_private.txt',
           "THE PI'S OWN ADDRESS", hl=['after 0 ms']))
S.append(T("Ask the internet router where it would send that packet, and it says: network is unreachable. It has no route to one nine two one six eight anything.", 'internet',
           'ip route get 192.168.1.20', '01_internet_route.txt', 'THE INTERNET HAS NO ROUTE', hl=['Network is unreachable'], where=False,
           show="Ask the internet router where it would send that packet, and it says: network is unreachable. It has no route to 192.168.x.x at all."))
A("That's by design. Private addresses are used inside millions of homes at the same time, so the internet never routes them. The packet dies at the first router.",
  dict(k='seq', head='Private addresses stay private', hosts=[dict(t="Friend's phone", s='198.51.100.25'), dict(t='Internet router', s='198.51.100.1'), dict(t='Pi', s='192.168.1.20')],
       msgs=[dict(f=0, t=1, l='to 192.168.1.20'), dict(f=1, t=2, l='no route', drop=1), dict(f=1, t=0, l='unreachable', hl=1)]))
S.append(T("So she uses the public address instead. Also instant. Also couldn't connect.", 'phone', 'curl -sS -m 3 http://203.0.113.2/',
           '01_phone_public.txt', 'THE PUBLIC ADDRESS', hl=["Couldn't connect to server"]))
S.append(T("A capture on the router's internet side shows why. The SYN from her phone arrives. The router answers with a reset, flags R: nothing on the router itself is listening on port eighty.", 'router',
           "tcpdump -n -i wan0 -c 2 'tcp port 80'", '01_tcpdump_wan.txt', 'CAPTURE ON THE ROUTER', hl=['Flags [S]', 'Flags [R.]'], where=False))
A("The router has no idea this knock was meant for the Pi. Nothing in the packet mentions the Pi. It's addressed to the router, so the router answers for itself.",
  dict(k='pkt', head='What the router receives', hl=[1, 2], fields=[dict(n='IP SOURCE', v=['198.51.100.25'], w=1.3), dict(n='IP DESTINATION', v=['203.0.113.2', '(the router)'], w=1.4), dict(n='TCP PORT', v=['80'], w=1), dict(n='FLAGS', v=['SYN'])]))
# ---------------- part 3
A("Part three: the forward rule.", dict(k='chapter', n=3, title='The forward rule', art='router'))
A("Port forwarding is a rewrite. Packets that arrive on one public port get a new destination: an inside address, and maybe another port.",
  dict(k='pkt', head='Destination NAT (DNAT)', hl=[1, 2], fields=[dict(n='ARRIVES FOR', v=['203.0.113.2', 'port 8080'], w=1.4), dict(n='REWRITTEN TO', v=['192.168.1.20', 'port 80'], w=1.4), dict(n='SOURCE', v=['unchanged', '198.51.100.25'], w=1.4)]))
S.append(T("Here's the rule on the router. Anything arriving on the internet interface for TCP port eighty eighty goes to the Pi, port eighty.", 'router',
           'iptables -t nat -S PREROUTING', '02_dnat_rule.txt', 'THE FORWARD RULE', hl=['--dport 8080', '--to-destination 192.168.1.20:80'],
           show="Here's the rule on the router. Anything arriving on the internet interface for TCP port 8080 goes to the Pi, port 80."))
A("This is what the port forwarding page in your router's settings creates. External port eighty eighty, internal address, internal port eighty. Will it work now?",
  dict(k='big', head='PREDICT', big='DOES IT<br>WORK NOW?', size=1, sub='public :8080 → 192.168.1.20:80', art='q'),
  show="This is what the port forwarding page in your router's settings creates. External port 8080, internal address, internal port 80. Will it work now?")
S.append(T("No. And this time it's not refused. It hangs for the full four seconds and times out. Something is silently eating the packets.", 'phone',
           'time curl -sS -m 4 http://203.0.113.2:8080/', '02_phone_curl_dropped.txt', 'STILL NOTHING', hl=['timed out', 'real']))
S.append(T("The router's forward counters explain it. The policy is drop, and the policy line has counted four packets: her SYN and its retries. None of our rules let traffic from the internet into the house.", 'router',
           'iptables -L FORWARD -v -n', '02_forward_counters.txt', 'THE FORWARD CHAIN', hl=['policy DROP 4 packets'], where=False))
A("So the rewrite worked, but the rewritten packet now has to be forwarded from the internet side to the home side, and the firewall drops it. Two separate jobs: rewrite, and allow.",
  dict(k='seq', head='Rewritten, then dropped', hosts=HS, msgs=[dict(f=0, t=1, l='SYN → 203.0.113.2:8080'), dict(f=1, t=2, l='to 192.168.1.20:80', drop=1, hl=1)]))
S.append(T("So we add one allow rule. Accept TCP to the Pi on port eighty, but only when the connection state is DNAT: packets that our forward rule rewrote. Nothing else from the internet gets in.", 'router',
           'iptables -S FORWARD', '03_forward_rules.txt', 'THE ALLOW RULE', hl=['--ctstate DNAT -j ACCEPT'], where=False))
S.append(T("And now her phone gets the gallery.", 'phone', 'curl -sS -m 4 http://203.0.113.2:8080/', '03_phone_curl.txt', 'IT WORKS', hl=['pi photo gallery']))
A("From the outside it looks like the router itself serves the page. Inside, every packet is passed to the Pi and back.",
  topo('THE PATH NOW', [['phone', 'router', 'SYN'], ['router', 'pi', 'SYN'], ['pi', 'router', 'DATA'], ['router', 'phone', 'DATA']], hl=['router']))
# ---------------- part 4
A("Part four: watch the rewrite.", dict(k='chapter', n=4, title='Watch the rewrite', art='server'))
S.append(T("The router's connection table, while her connection is open.", 'router', 'conntrack -L -p tcp --dport 8080', '03_conntrack.txt',
           'THE CONNECTION TABLE', where=False))
S.append(T("Read one entry in two halves. The original direction: from her phone to two oh three dot zero dot one thirteen dot two, port eighty eighty. The reply direction: from one nine two one six eight one twenty, port eighty.", 'router',
           'conntrack -L -p tcp --dport 8080', '03_conntrack.txt', 'TWO DIRECTIONS', hl=['dst=203.0.113.2', 'dport=8080', 'src=192.168.1.20', 'sport=80'], where=False,
           show="Read one entry in two halves. Original direction: phone → 203.0.113.2, port 8080. Reply direction: from 192.168.1.20, port 80."))
A("That's how replies find their way home. The Pi answers from port eighty, and the router rewrites the source back to its public address and port eighty eighty before it leaves.",
  dict(k='seq', head='Both directions are rewritten', hosts=HS, msgs=[dict(f=0, t=1, l='SYN  dst 203.0.113.2:8080'), dict(f=1, t=2, l='SYN  dst 192.168.1.20:80'), dict(f=2, t=1, l='SYN-ACK  src 192.168.1.20:80'), dict(f=1, t=0, l='SYN-ACK  src 203.0.113.2:8080', hl=1)]),
  show="That's how replies find their way home. The Pi answers from port 80, and the router rewrites the source back to its public address and port 8080 before it leaves.")
S.append(T("On the Pi, a capture shows the SYN arriving for its own address, port eighty, and coming from her phone's real address.", 'pi',
           "tcpdump -n -i eth0 -c 2 'tcp port 80 and tcp[tcpflags] & tcp-syn != 0'", '03_tcpdump_pi.txt', 'CAPTURE ON THE PI', hl=['198.51.100.25', '192.168.1.20.80'], where=False))
S.append(T("The web server's log agrees. Two visitors: the laptop from inside, and one nine eight dot fifty one dot one hundred dot twenty five from the internet. Only the destination was rewritten, so the Pi knows exactly who is knocking.", 'pi',
           'grep GET /tmp/pflab-web.log', '03_pi_weblog.txt', "THE PI'S LOG", hl=['192.168.1.10', '198.51.100.25'],
           show="The web server's log agrees. Two visitors: the laptop from inside, and 198.51.100.25 from the internet. Only the destination was rewritten, so the Pi knows exactly who is knocking."))
S.append(T("One surprise. From inside the house, the public address fails. Connection refused.", 'laptop', 'curl -sS -m 3 http://203.0.113.2:8080/',
           '04_laptop_public.txt', 'FROM INSIDE?', hl=["Couldn't connect to server"]))
A("Our rule only matches packets arriving on the internet interface. The laptop's packet comes in from the house side, so the router answers for itself. Some routers add a hairpin or NAT loopback rule for this. Inside, just use the inside name.",
  dict(k='compare', head='NO HAIRPIN NAT', a=dict(t='FROM OUTSIDE', lines=['203.0.113.2:8080', 'matches -i wan0 → Pi']), b=dict(t='FROM INSIDE', lines=['arrives on br0', 'no match → refused', 'use pi.home']), art='router'))
# ---------------- part 5
A("Part five: who else can now reach you.", dict(k='chapter', n=5, title='Who else<br>can reach you?', art=dict(k='shield', bad=True)))
A("Your friend also wants to log in to the Pi. So we forward a second port, twenty two twenty two, to SSH on port twenty two. A different number. Surely nobody will find that?",
  dict(k='big', head='SECOND FORWARD', big=':2222 → PI:22', size=1, sub='SSH on an unusual port', art=dict(k='lock', open=True)),
  show="Your friend also wants to log in to the Pi. So we forward a second port, 2222, to SSH on port 22. A different number. Surely nobody will find that?")
S.append(T("Meet the scanner, a random machine on the internet. It tries four ports. Twenty two and eighty are refused by the router. Twenty two twenty two and eighty eighty: succeeded. Both doors found in about a second.", 'scanner',
           'for p in 22 80 2222 8080; do nc -zv -w 2 203.0.113.2 $p; done', '05_scanner_scan.txt', 'A STRANGER SCANS YOU', hl=['2222 port [tcp/*] succeeded!', '8080 port [tcp/http-alt] succeeded!'], where=False))
S.append(T("And it doesn't even have to guess what's behind the door. The service introduces itself: SSH, and the software version.", 'scanner',
           'nc -w 2 203.0.113.2 2222 < /dev/null', '05_scanner_banner.txt', 'THE BANNER', hl=['SSH-2.0-OpenSSH_9.6']))
A("That's the rule to remember. A forwarded port is open to the whole internet, not just to your friend. Real scanners sweep every public address, all day long. A different port number hides nothing.",
  topo('OPEN TO EVERYONE', [['scan', 'router', 'SYN'], ['router', 'pi', 'SYN'], ['phone', 'router', 'SYN'], ['router', 'pi', 'SYN']], hl=['pi']))
A("If you know where your friend connects from, say so in the rule. We replace the SSH allow rule with one that only accepts her address, one nine eight dot fifty one dot one hundred dot twenty five.",
  dict(k='pkt', head='Allow only one source', hl=[0], fields=[dict(n='SOURCE', v=['198.51.100.25', 'only'], w=1.5), dict(n='DESTINATION', v=['192.168.1.20'], w=1.4), dict(n='PORT', v=['22'], w=.9), dict(n='STATE', v=['DNAT'], w=1)]),
  show="If you know where your friend connects from, say so in the rule. We replace the SSH allow rule with one that only accepts her address, 198.51.100.25.")
S.append(T("The scanner now times out: dropped, silently.", 'scanner', 'nc -zv -w 2 203.0.113.2 2222', '05_scanner_after.txt', 'THE SCANNER, AFTER', hl=['timed out']))
S.append(T("Your friend still gets in.", 'phone', 'nc -zv -w 2 203.0.113.2 2222', '05_phone_after.txt', 'YOUR FRIEND, AFTER', hl=['succeeded!']))
A("Most people don't have a fixed address, though. For logins, the better answer is usually a VPN like WireGuard: one encrypted port, and nothing answers anyone without the right key. That's a future lab.",
  dict(k='compare', head='FOR REMOTE LOGIN', a=dict(t='PORT FORWARD', lines=['Visible to every scanner', 'Service exposed directly']), b=dict(t='VPN (WIREGUARD)', lines=['Silent without the key', 'Login stays inside']), art='lock'))
# ---------------- part 6
A("Part six: what a network engineer checks.", dict(k='chapter', n=6, title='What an engineer<br>checks', art='laptop'))
S.append(T("First: is the forward rule even being hit? The counters on each DNAT rule tell you. Packets arrived for eighty eighty and twenty two twenty two.", 'router',
           'iptables -t nat -v -S PREROUTING', '06_nat_counters.txt', 'IS THE RULE HIT?', hl=['--dport 8080 -c 8', '--dport 2222 -c 5'], where=False,
           show="First: is the forward rule even being hit? The counters on each DNAT rule tell you. Packets arrived for 8080 and 2222."))
S.append(T("Second: does the firewall let it through? The number pairs after dash c are packets and bytes. The web forward and the SSH forward, locked to one source, both count traffic. And the policy line counts what was dropped, including the scanner.", 'router',
           'iptables -v -S FORWARD', '06_forward_counters.txt', 'IS IT ALLOWED?', hl=['-P FORWARD DROP', '--ctstate DNAT', '198.51.100.25/32'], where=False,
           show="Second: does the firewall let it through? The number pairs after -c are packets and bytes. The web forward and the SSH forward, locked to one source, both count traffic. And the policy line counts what was dropped, including the scanner."))
A("Third, before any of this: is your router's internet address really public? If it starts with one hundred dot sixty four up to one hundred dot one twenty seven, or with ten, or one nine two one six eight, your provider uses carrier grade NAT. Then no forward on your router can work, and you need a VPN or a relay.",
  dict(k='big', head='CHECK THE WAN ADDRESS', big='CARRIER-GRADE<br>NAT?', size=1, sub='100.64.0.0/10, 10.x or 192.168.x on the WAN = no forwarding', art='globe'),
  show="Third, before any of this: is your router's internet address really public? If it is in 100.64.0.0/10, 10.x or 192.168.x, your provider uses carrier-grade NAT. Then no forward on your router can work, and you need a VPN or a relay.")
A("And always test from outside. A phone on mobile data is perfect. A test from inside the house can fail even when the forward is fine, as we just saw.",
  dict(k='bullets', head='THE CHECKLIST', items=['Is the WAN address public? (CGNAT)', 'Does the DNAT counter go up?', 'Does FORWARD allow it?', 'Is the server listening?', 'Test from outside, not from home'], art='laptop'))
A("So, the recap. The internet can't route to private addresses. A forward rewrites the destination, a firewall rule must allow it, and the door is open to everyone unless you limit it.",
  dict(k='bullets', head='RECAP', items=['Private addresses are not routed', 'DNAT: rewrite the destination', 'FORWARD: allow the rewritten traffic', 'Open to all: limit or use a VPN'], art='shield'))
A("Which service at home would you actually open to the internet, and would you use a port forward or a VPN? Tell me in the comments.",
  dict(k='big', head='YOUR CALL', big='FORWARD<br>OR VPN?', size=1, sub='tell me in the comments', art='router'))
A("And subscribe to Packet Secrets for a new lab every couple of days.",
  dict(k='big', head='PACKET SECRETS', big='SUBSCRIBE', sub='a new lab every couple of days', art='globe'))

import re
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
S = split_long(S)

D = dict(channel='packet', title='Port Forwarding Explained: Reach Your Home Server (Real Linux Lab)', intro_chapter='Intro', right='REAL LAB',
         speed=0.93, engine=2, seed=3,
         thumb=dict(kicker='REAL LINUX LAB', title='WHO ELSE<br>GOT IN?', size=190, sub='PORT FORWARDING', art=dict(k='lock', open=True)),
         segments=S)
json.dump(D, open(os.path.join(H, 'script.json'), 'w'), ensure_ascii=False, indent=1)
print(len(S), 'segments', sum(len(s['say'].split()) for s in S), 'words')
