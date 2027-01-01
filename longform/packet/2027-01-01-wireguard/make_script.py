import json, os, re
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, 'out')
def rd(f):  # whole lines (the engine wraps them)
    L = [l.rstrip().expandtabs(8) for l in open(os.path.join(O, f + '.txt')).read().rstrip('\n').split('\n')]
    while L and L[0] == '': L.pop(0)
    return L
def cmd(f):
    on, c = open(os.path.join(O, f + '.cmd')).read().rstrip('\n').split('|', 1)
    return on, c
NO = [dict(id='laptop', t='laptop', s='10.2.0.50'), dict(id='home', t='home router', s='198.51.100.20'), dict(id='internet', t='internet', s='public only'),
      dict(id='office', t='office router', s='203.0.113.10'), dict(id='server', t='file server', s='10.1.0.10')]
def T(say, f, head=None, hl=None, show=None, where=True, hold=0.9):
    on, c = cmd(f); out = rd(f) if os.path.getsize(os.path.join(O, f + '.txt')) else []
    card = dict(k='term', cmd=c, out=out, prompt=on + '$')
    if head: card['head'] = head
    if hl: card['hl'] = hl
    if where and max(map(len, out + [c + '      '])) <= 62: card['where'] = dict(on=on, nodes=NO, link=True)
    s = dict(say=say, card=card, hold=hold)
    if show: s['show'] = show
    return s
TOPO = dict(nodes=[dict(id='laptop', x=170, y=560, label='laptop', sub='10.2.0.50', w=220),
                   dict(id='home', x=500, y=360, label='home router', sub='198.51.100.20', w=250),
                   dict(id='internet', x=900, y=170, label='internet', sub='public only', w=250),
                   dict(id='office', x=1300, y=360, label='office router', sub='203.0.113.10', w=250),
                   dict(id='server', x=1620, y=560, label='file server', sub='10.1.0.10', w=220)],
            links=[['laptop', 'home'], ['home', 'internet'], ['internet', 'office'], ['office', 'server']])
def topo(head, pkts, hl=None, tunnel=False):
    c = dict(k='topo', head=head, **json.loads(json.dumps(TOPO)), pkts=pkts)
    if tunnel: c['links'].append(['home', 'office', 'WireGuard tunnel'])
    if hl: c['hl'] = hl
    return c
S = []
A = lambda say, card, **k: S.append(dict(say=say, card=card, **k))
HS = [dict(t='home router', s='198.51.100.20'), dict(t='internet', s='sees only UDP'), dict(t='office router', s='203.0.113.10')]
HS4 = [dict(t='laptop', s='10.2.0.50'), dict(t='home wg', s='10.99.0.2'), dict(t='office wg', s='10.99.0.1'), dict(t='file server', s='10.1.0.10')]
VER = open(os.path.join(O, 'wg-version.txt')).read().split()[1]
HK = re.findall(r'length (\d+)', open(os.path.join(O, '07-tcpdump-internet.txt')).read())
NUDP = open(os.path.join(O, '17b-count-wire.txt')).read().strip()

# ---------------- intro
A("You're at home. The company file server is at the office, at ten dot one dot zero dot ten. You type that address, and the internet itself answers: no idea where that is.",
  topo('HOME → OFFICE', [['laptop', 'home', 'PING'], ['home', 'internet', 'PING'], ['internet', 'office', '?', 'drop']], hl=['internet']),
  show="You're at home. The file server is at the office, 10.1.0.10. You type it, and the internet answers: no idea where that is.")
A("Today we fix that with a WireGuard tunnel between the two sites. The tunnel will come up on the first try, and the server still won't answer. Twice. Both failures teach the one idea that makes WireGuard click.",
  dict(k='big', head='TODAY', big='SITE-TO-SITE<br>VPN', size=1, sub='WireGuard between a home and an office', art=dict(k='lock')),
  show="Today: a WireGuard tunnel between two sites. It comes up first try, and the server still won't answer. Twice.")
A("Everything on screen is real: Linux network namespaces, and wireguard-go version " + VER + ", the official userspace WireGuard. This cloud kernel has no WireGuard module, but the protocol and the commands are the same.",
  dict(k='bullets', head='THE LAB', items=['Two sites + an "internet" router', 'wireguard-go ' + VER + ' + wg tools', 'Documentation IPs for the internet', 'Every output is real'], art='laptop'),
  show="Real lab: Linux namespaces, wireguard-go " + VER + " (official userspace WireGuard), documentation addresses.")

# ---------------- part 1
A("Part one: why you can't just reach it.", dict(k='chapter', n=1, title="Why you can't just reach it", art='globe'))
A("Two normal networks. The office LAN is ten dot one, the home LAN is ten dot two. Each router has one public address and does NAT, like every home router.",
  topo('TWO SITES', [['laptop', 'home', 'NAT'], ['office', 'server', 'LAN']], hl=['home', 'office']),
  show="Office LAN 10.1.0.0/24, home LAN 10.2.0.0/24. Each router: one public address + NAT.")
S.append(T("So the laptop pings the server. The error doesn't come from the office. It comes from one nine eight dot fifty-one dot one hundred dot one, the internet router right outside our house: destination net unreachable.", '01-ping-before', 'THE PROBLEM',
           hl=['From 198.51.100.1', 'Destination Net Unreachable'], show="The error comes from 198.51.100.1, the internet router outside the house: Destination Net Unreachable."))
S.append(T("Its routing table shows why. It knows the two public networks and nothing else. Ten dot addresses are private. Thousands of offices use them, so the internet never routes them.", '02-route-internet', "THE INTERNET'S ROUTES",
           hl=['198.51.100.0/24', '203.0.113.0/24'], show="It only knows the public networks. 10.x addresses are private, so the internet never routes them."))
S.append(T("And the office's public address doesn't help either. Nothing there is open to the world, which is exactly how it should be.", '02b-curl-public', "THE OFFICE'S PUBLIC IP",
           hl=["Couldn't connect to server"]))
A("You could forward a port, like in our last lab, but then the whole internet can knock on the file server. A VPN does the opposite: it carries the private packets inside encrypted ones that only the other router can open.",
  dict(k='compare', head='TWO WAYS IN', a=dict(t='PORT FORWARD', lines=['Opens a port to everyone', 'Server is exposed']), b=dict(t='VPN TUNNEL', lines=['Only the other site', 'Everything encrypted']), art='shield'))

# ---------------- part 2
A("Part two: keys, not passwords.", dict(k='chapter', n=2, title='Keys, not passwords', art=dict(k='lock')))
S.append(T("Each router makes a key pair. wg genkey makes the private key, which never leaves the machine. wg pubkey turns it into the public key, and that short line is the router's whole identity.", '03-keys-office', 'OFFICE KEY PAIR',
           show="wg genkey: private key, stays here. wg pubkey: public key, the router's identity."))
S.append(T("The home router does the same. Then the two sides swap public keys, over email, chat, anything. They're not secret.", '03-keys-home', 'HOME KEY PAIR'))
S.append(T("Here is the office side, read back from the running interface with the private key hidden. One peer: its public key, where to reach it, and allowed IPs, the tunnel address on the other end. Remember that line.", '04-conf-office', 'OFFICE · TUNNEL CONFIG',
           hl=['AllowedIPs = 10.99.0.2/32', 'Endpoint = 198.51.100.20:51820'], where=False))
S.append(T("The home router points at the office the same way. Notice what's missing: no latest handshake. The routers haven't talked yet. WireGuard stays silent until there's a packet to send.", '05-wg-before', 'BEFORE ANY TRAFFIC',
           hl=['allowed ips: 10.99.0.1/32'], where=False))

# ---------------- part 3
A("Part three: the first handshake.", dict(k='chapter', n=3, title='The first handshake', art='router'))
A("Predict: the home router pings the office router's tunnel address, ten dot ninety-nine dot zero dot one. Does it work right away, or does it need setup time?",
  dict(k='big', head='PREDICT', big='PING THE<br>TUNNEL?', size=1, sub='ping 10.99.0.1 from the home router', art='q'),
  show="Predict: ping the office router's tunnel address, 10.99.0.1. Instant, or does it need setup time?")
S.append(T("It works on the first packet. The first reply takes a little longer, because a handshake happens in front of it.", '06-ping-tunnel', 'IT WORKS',
           hl=['0% packet loss', 'time=4.23 ms'] if 'time=4.23 ms' in open(os.path.join(O, '06-ping-tunnel.txt')).read() else ['0% packet loss']))
S.append(T("This is what the internet router saw during that ping. Four UDP packets on port five one eight two zero. A " + HK[0] + " byte handshake initiation, a " + HK[1] + " byte response, then the ping and its reply, " + HK[2] + " bytes each.", '07-tcpdump-internet', 'WHAT THE INTERNET SEES',
           hl=['UDP, length ' + HK[0], 'UDP, length ' + HK[1]], show="The internet router saw 4 UDP packets on port 51820: handshake initiation (" + HK[0] + " B), response (" + HK[1] + " B), then ping and reply (" + HK[2] + " B)."))
A("One round trip and both sides share fresh session keys. From then on every packet is encrypted and authenticated, and a new handshake happens every couple of minutes.",
  dict(k='seq', head='THE HANDSHAKE', hosts=HS, msgs=[dict(f=0, t=2, l='INITIATION · ' + HK[0] + ' B'), dict(f=2, t=0, l='RESPONSE · ' + HK[1] + ' B'), dict(f=0, t=2, l='DATA · ping', hl=1), dict(f=2, t=0, l='DATA · reply', hl=1)]),
  show="One round trip gives both sides fresh session keys. Then every packet is encrypted.")
A("Inside, a data packet is simple. An outer IP header between the two public addresses, UDP, a small WireGuard header with a counter, and then the whole original packet, encrypted, with a sixteen byte tag that proves nobody changed it.",
  dict(k='pkt', head='ONE WIREGUARD DATA PACKET', hl=[3], fields=[dict(n='OUTER IP', v=['198.51.100.20', '→ 203.0.113.10'], w=1.4), dict(n='UDP', v=['51820'], w=0.8),
       dict(n='WG HEADER', v=['type 4', 'counter'], w=1), dict(n='ENCRYPTED', v=['10.2.0.50 → 10.1.0.10', 'the real packet'], w=1.8), dict(n='TAG', v=['16 bytes'], w=0.8)]),
  show="Outer IP + UDP + a small WireGuard header, then the original packet, encrypted, plus a 16-byte tag.")
S.append(T("And wg show now has a latest handshake and byte counters. Tunnel up. So the laptop can reach the file server now, right?", '08-wg-after', 'TUNNEL UP',
           hl=['latest handshake', 'transfer:'], where=False))

# ---------------- part 4
A("Part four: the tunnel nobody uses.", dict(k='chapter', n=4, title='The tunnel nobody uses', art='laptop'))
S.append(T("No. First real failure. Exactly the same error as before, from the internet router. The packet never went near the tunnel.", '09-ping-lan-fail', 'FAILURE ONE',
           hl=['From 198.51.100.1', 'Destination Net Unreachable']))
S.append(T("Ask the home router where it would send that packet. Via the internet, out wan zero. A tunnel only carries what the routing table sends into it, and nothing sends ten dot one there.", '10-route-get', 'WHERE WOULD IT GO?',
           hl=['via 198.51.100.1 dev wan0'], show="Via 198.51.100.1, out wan0. A tunnel only carries what the routing table sends into it."))
S.append(T("The fix on the home side: add the office LAN to this peer's allowed IPs, and a route for it into the tunnel.", '11-fix-home', 'FIX ON THE HOME SIDE',
           hl=['10.1.0.0/24'], where=False))
S.append(T("Now the same question gets a different answer: dev wg home. The packet will go into the tunnel.", '11b-route-get', 'NOW IT GOES IN',
           hl=['dev wg-home'], show="Now: dev wg-home. The packet goes into the tunnel."))

# ---------------- part 5
A("Part five: the packet that vanished.", dict(k='chapter', n=5, title='The packet that vanished', art='q'))
A("Predict again. The route is there, the tunnel is up. Does the laptop reach the server now?",
  dict(k='big', head='PREDICT', big='NOW?', size=1, sub='route into the tunnel · handshake done', art='q'))
S.append(T("Second failure, and a stranger one. No error at all this time. The packets just disappear.", '12-ping-lan-fail2', 'FAILURE TWO',
           hl=['100% packet loss']))
S.append(T("So we listen at each hop. On the home tunnel interface, both echo requests go in. So far, so good.", '12-tcpdump-home-wg', 'HOME · INTO THE TUNNEL',
           hl=['10.2.0.50 > 10.1.0.10', '2 packets captured'], where=False))
S.append(T("On the office tunnel interface: zero packets. The encrypted packets arrived. The office router decrypted them. And then it threw them away.", '12-tcpdump-office-wg', 'OFFICE · OUT OF THE TUNNEL',
           hl=['0 packets captured'], where=False))
A("Here's why. Allowed IPs is not just a route. It's also a filter on the way in. After decrypting, the office checks the inner source address: is ten dot two dot zero dot fifty allowed from this peer? The list only says ten dot ninety-nine dot zero dot two, so the packet is dropped.",
  dict(k='seq', head='CRYPTOKEY ROUTING', hosts=HS4, msgs=[dict(f=0, t=1, l='ping 10.1.0.10'), dict(f=1, t=2, l='encrypted · OK'), dict(f=2, t=3, l='src 10.2.0.50 not allowed', drop=1, hl=1)]),
  show="AllowedIPs is a route going out AND a filter coming in. Source 10.2.0.50 is not allowed → dropped.")
S.append(T("The office router's list proves it. For the home peer, only ten dot ninety-nine dot zero dot two.", '13-wg-office', "OFFICE'S ALLOWED IPS",
           hl=['10.99.0.2/32'], where=False, show="For the home peer, only 10.99.0.2/32."))
A("This is what WireGuard calls cryptokey routing. Each peer's key is tied to a list of addresses. Going out, the list picks which peer. Coming in, it checks the packet really belongs to that peer. So a peer can only send from the addresses you gave it.",
  dict(k='compare', head='ALLOWED IPS DOES TWO JOBS', a=dict(t='GOING OUT', lines=['Destination in list?', '→ encrypt for that peer']), b=dict(t='COMING IN', lines=['Source in list?', '→ else drop silently']), art=dict(k='lock')),
  show="Cryptokey routing: going out, the list picks the peer. Coming in, it checks the sender. A peer can only use its own addresses.")
S.append(T("So the office side gets the mirror fix: the home LAN, ten dot two, on the home peer, and a route back into the tunnel.", '14-fix-office', 'FIX ON THE OFFICE SIDE',
           hl=['10.2.0.0/24'], where=False, show="The mirror fix on the office: 10.2.0.0/24 on the home peer + a route into the tunnel."))
S.append(T("Both tunnel addresses and the home LAN are allowed now.", '14b-wg-office', 'OFFICE · AFTER THE FIX',
           hl=['10.2.0.0/24'], where=False))

# ---------------- part 6
A("Part six: it works, and what the internet sees.", dict(k='chapter', n=6, title='It works', art='server'))
S.append(T("Replies, under half a millisecond. Look at the TTL, sixty-two: two routers crossed. The tunnel looks like a single hop, the internet in between is invisible.", '15-ping-lan-ok', 'IT WORKS',
           hl=['ttl=62', '0% packet loss']))
S.append(T("And the file server answers the laptop.", '16-curl-ok', 'THE FILE SERVER', hl=['budget-2027.xlsx']))
S.append(T("The server's log shows the laptop's real address, ten dot two dot zero dot fifty. No NAT inside the tunnel, so the office can still see which machine is asking.", '18-server-log', "THE SERVER'S LOG",
           hl=['10.2.0.50'], where=False, show="The log shows the laptop's real address, 10.2.0.50. No NAT in the tunnel."))
A("Meanwhile the internet router captured everything that crossed it while the page loaded twice.",
  topo('ENCRYPTED ACROSS THE INTERNET', [['laptop', 'home', 'GET /'], ['home', 'office', 'UDP 51820 · encrypted'], ['office', 'server', 'GET /']], hl=['internet'], tunnel=True))
S.append(T(NUDP + " UDP packets went by. How many of them contain the word budget, which is right there in the page?", '17b-count-wire', 'THE CAPTURE', hl=[NUDP],
           show=NUDP + " UDP packets crossed the internet router. How many contain the word \"budget\"?"))
S.append(T("Zero. To anyone in between, the tunnel is just random-looking UDP between two public addresses.", '17-grep-wire', 'WHAT THE INTERNET SEES', hl=['0']))

# ---------------- engineer + recap
A("What a network engineer checks.", dict(k='chapter', n=7, title='What an engineer checks', art='laptop'))
S.append(T("First, wg show. Latest handshake should be recent, under about two minutes while traffic flows. And transfer should grow in both directions. Sent but never received usually means a firewall or a wrong endpoint.", '19-wg-final', 'CHECK 1 · WG SHOW',
           hl=['latest handshake', 'transfer:', '10.1.0.0/24'], where=False))
S.append(T("Second, the MTU. The tunnel interface is fourteen twenty, not fifteen hundred. WireGuard keeps eighty bytes for its own headers.", '20-mtu', 'CHECK 2 · MTU', hl=['mtu 1420'], where=False,
           show="The tunnel MTU is 1420, not 1500: 80 bytes are kept for WireGuard's headers."))
S.append(T("Test it with don't-fragment pings. A thirteen ninety-two byte payload, plus twenty eight bytes of headers, is exactly fourteen twenty. It goes through.", '21-ping-df-ok', 'BIGGEST PACKET THAT FITS', hl=['1392(1420)', '0% packet loss'], where=False,
           show="1392 bytes + 28 bytes of headers = 1420. It fits."))
S.append(T("One byte more, and the home router refuses: frag needed, M T U fourteen twenty. If that message gets blocked somewhere, big downloads hang while small pings work. That's the classic VPN bug.", '22-ping-df-big', 'ONE BYTE TOO MANY', hl=['Frag needed and DF set (mtu = 1420)'], where=False,
           show="One byte more: Frag needed, mtu = 1420. If this message is blocked, big transfers hang while pings work."))
A("So the checklist: handshake recent, counters growing both ways, allowed IPs covering both LANs on both sides, a route into the tunnel, and the MTU tested end to end.",
  dict(k='bullets', head='THE CHECKLIST', items=['wg show → recent handshake?', 'transfer grows both ways?', 'AllowedIPs: both LANs, both sides', 'ip route get → dev wg?', 'DF ping at 1392 / 1393'], art='laptop'))
A("Recap. WireGuard gives each site a key pair and a short list of allowed addresses per peer. The list routes packets into the tunnel and filters what comes out. Forget one side of it, and packets vanish without an error.",
  topo('RECAP', [['laptop', 'home', 'PING'], ['home', 'office', 'encrypted'], ['office', 'server', 'PING']], hl=['home', 'office'], tunnel=True),
  show="Recap: a key pair per site, and per peer a list of allowed addresses that routes AND filters. Forget one side, packets vanish.")
A("Question for the comments: for a ten-person office, would you connect the sites like this, or give every laptop its own VPN to the office? Tell me why.",
  dict(k='big', head='YOUR TURN', big='SITE-TO-SITE<br>OR PER LAPTOP?', size=1, sub='tell me in the comments', art='q'))
A("If this lab helped, subscribe. Every episode is a real network you can rebuild yourself.",
  dict(k='big', head='PACKET SECRETS', big='SUBSCRIBE', size=1, sub='real Linux labs, real output', art='globe'))

SHOW = {"You could forward a port": "Port forwarding opens the server to everyone. A VPN carries private packets inside encrypted ones only the other router can open.",
        "Here is the office side": "The office config (private key hidden): one peer, its public key, its endpoint, and AllowedIPs. Remember that line.",
        "The home router points": "Home points at the office the same way. No latest handshake yet: WireGuard stays silent until there's traffic.",
        "First, wg show.": "wg show: latest handshake recent? Transfer growing both ways? Sent but never received = firewall or wrong endpoint."}
for s_ in S:
    for k, v in SHOW.items():
        if s_['say'].startswith(k): s_['show'] = v
SC = dict(channel='packet', title="WireGuard Site-to-Site VPN: Connect Home and Office (Real Linux Lab)", intro_chapter='Intro', right='REAL LAB',
          speed=0.93, engine=2, seed=5,
          thumb=dict(kicker='REAL LINUX LAB', title='TUNNEL UP.<br>PING DEAD.', size=140, sub='THE ONE WIREGUARD SETTING', art=dict(k='lock')),
          segments=S)
json.dump(SC, open(os.path.join(H, 'script.json'), 'w'), ensure_ascii=False, indent=1)
print(len(S), 'segments', sum(len(s['say'].split()) for s in S), 'words')
