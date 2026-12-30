import json, os
H = os.path.dirname(os.path.abspath(__file__)); O = os.path.join(H, 'out')
def rd(f, W=80):
    L = []
    for l in open(os.path.join(O, f + '.txt')).read().rstrip('\n').split('\n'):
        l = l.rstrip()
        while len(l) > W: L.append(l[:W]); l = l[W:]
        L.append(l)
    while L and L[0] == '': L.pop(0)
    return L
def cmd(f):
    on, c = open(os.path.join(O, f + '.cmd')).read().rstrip('\n').split('|', 1)
    return on, c
def dead(f): return [l for l in rd(f) if l.startswith('2.2.2.2')][0].split()[4]
NO = [dict(id='pcA', t='pcA · office A', s='10.1.0.10'), dict(id='r1', t='r1', s='office A router'),
      dict(id='sw', t='switch', s='main link'), dict(id='r3', t='r3', s='backup site'), dict(id='r2', t='r2', s='office B router')]
def T(say, f, head=None, hl=None, show=None, where=True, hold=0.8, W=84):
    on, c = cmd(f); out = rd(f, W); card = dict(k='term', cmd=c, out=out, prompt=on + '$')
    if head: card['head'] = head
    if hl: card['hl'] = hl
    if where and max(map(len, out + [c + '      '])) <= 62: card['where'] = dict(on=on, nodes=NO)
    s = dict(say=say, card=card, hold=hold)
    if show: s['show'] = show
    return s
TOPO = dict(nodes=[dict(id='pcA', x=140, y=340, label='pcA', sub='10.1.0.10', w=220),
                   dict(id='r1', x=500, y=340, label='r1', sub='office A', w=200),
                   dict(id='sw', x=850, y=120, label='switch', sub='main link', w=230),
                   dict(id='r3', x=850, y=575, label='r3', sub='backup site', w=230),
                   dict(id='r2', x=1200, y=340, label='r2', sub='office B', w=200),
                   dict(id='pcB', x=1560, y=340, label='pcB', sub='10.2.0.10', w=220)],
            links=[['pcA', 'r1'], ['r1', 'sw', 'cost 10'], ['sw', 'r2'], ['r1', 'r3', 'cost 100'], ['r3', 'r2', 'cost 100'], ['r2', 'pcB']])
def topo(head, pkts, hl=None, drop_sw=False):
    c = dict(k='topo', head=head, **json.loads(json.dumps(TOPO)), pkts=pkts)
    if hl: c['hl'] = hl
    if drop_sw: c['nodes'][2]['sub'] = 'NOT FORWARDING'
    return c
S = []
A = lambda say, card, **k: S.append(dict(say=say, card=card, **k))
HS3 = [dict(t='pcA', s='10.1.0.10'), dict(t='r1', s='office A'), dict(t='r2', s='office B')]

# ---------------- intro
A("Two offices, two links. The main link dies, but every cable still looks fine. How long until your traffic finds the other way? In this lab, thirty-three seconds.",
  dict(k='title', kicker='PACKET SECRETS · LAB', title='How Routers<br>Find Paths', sub='OSPF in a real three-router lab', art='router'))
A("That's thirty-three seconds of frozen video calls and failed payments.",
  dict(k='big', head='MEASURED IN THIS LAB', big='33 SECONDS', size=1, sub='main link dead, backup not yet used', art=dict(k='shield', bad=True)))
A("Today we build the network, let OSPF find the paths by itself, break it in the sneakiest way, and cut that outage to under four seconds.",
  dict(k='bullets', head='TODAY', items=['Three routers, no routing yet', 'Turn on OSPF, read what it learned', 'Break the main link (quietly)', 'From 33 seconds to under 4'], art='server'))
A("Everything on screen comes from a real Linux lab: network namespaces, and FRRouting, the open source routing software used in real network gear.",
  dict(k='big', head='RULE', big='REAL OUTPUT<br>ONLY', size=1, sub='Linux network namespaces · FRRouting 8.4 (zebra + ospfd)', art='laptop'))

# ---------------- part 1
A("Part one: two offices.", dict(k='chapter', n=1, title='Two offices', art='globe'))
A("Office A has a computer, pcA, behind router r1. Office B has pcB behind router r2. The main link between them runs through a switch. There is also a backup path through a third site, r3.",
  topo('THE NETWORK', [['pcA', 'r1', 'PING'], ['r1', 'sw', 'PING'], ['sw', 'r2', 'PING'], ['r2', 'pcB', 'PING']], hl=['sw']))
A("OSPF scores every link with a cost, and lower is better. The main link costs ten. Each backup hop costs a hundred, like a slow backup line. So the backup is only for emergencies.",
  dict(k='bars', head='OSPF COST PER LINK (LOWER WINS)', items=[dict(v=10, l='r1 → r2 main', hl=True), dict(v=100, l='r1 → r3'), dict(v=100, l='r3 → r2')]))
A("Cables are plugged in and every interface has an address. Guess first: can pcA reach pcB?",
  dict(k='big', head='GUESS FIRST', big='CAN pcA<br>REACH pcB?', size=1, sub='addresses set · no routing configured', art='laptop'))
S.append(T("No. And look at who answers: ten dot one dot zero dot one. That's r1, saying destination net unreachable.", '01-ping-before', 'THE PROBLEM',
           hl=['Destination Net Unreachable', '100% packet loss'],
           show="No. And look at who answers: 10.1.0.1. That's r1, saying Destination Net Unreachable."))
S.append(T("r1's routing table explains why. It only knows the three networks plugged straight into it. Office B, ten dot two, is simply not there.", '02-route-before',
           "R1 KNOWS ONLY ITS OWN CABLES", hl=['dev to2', 'dev to3', 'dev lan'],
           show="r1's routing table explains why. It only knows the three networks plugged straight into it. Office B, 10.2.0.0/24, is simply not there."))
A("So the packet dies at the first router. r1 has no idea where office B is, and tells pcA so.",
  dict(k='seq', head='NO ROUTE, NO DELIVERY', hosts=HS3, msgs=[dict(f=0, t=1, l='to 10.2.0.10'), dict(f=1, t=2, l='no route', drop=1), dict(f=1, t=0, l='net unreachable', hl=1)]))
A("You could type static routes on every router. With three routers, fine. With thirty, and links that fail, nobody keeps up. That's the job of a routing protocol.",
  dict(k='compare', head='WHO TELLS R1 ABOUT OFFICE B?', a=dict(t='STATIC ROUTES', lines=['Typed by hand', 'Never react to failures']), b=dict(t='OSPF', lines=['Routers tell each other', 'Recalculate on failure']), art='router'))

# ---------------- part 2
A("Part two: turn on OSPF.", dict(k='chapter', n=2, title='Turn on OSPF', art='router'))
S.append(T("This is r1's whole OSPF config. A router ID, every ten dot network in area zero, no OSPF on the office LAN port, and cost one hundred on the backup link.", '00-config',
           "R1'S ENTIRE OSPF CONFIG", hl=['network 10.0.0.0/8 area 0', 'ip ospf cost 100'],
           show="This is r1's whole OSPF config: a router ID, every 10.x network in area 0, no OSPF packets on the office LAN port, and cost 100 on the backup link."))
A("Each router now sends a hello every ten seconds on its links. When two routers hear each other, they swap everything they know about their links.",
  dict(k='seq', head='HELLO, THEN SHARE THE MAP', hosts=[dict(t='r1', s='1.1.1.1'), dict(t='r2', s='2.2.2.2'), dict(t='r3', s='3.3.3.3')],
       msgs=[dict(f=0, t=1, l='hello'), dict(f=1, t=0, l='hello'), dict(f=0, t=2, l='hello'), dict(f=2, t=0, l='hello'), dict(f=1, t=0, l='my links (LSA)', hl=1), dict(f=2, t=0, l='my links (LSA)', hl=1)]))
S.append(T("Less than a minute later, r1 has two neighbors: router two point two point two point two over the switch, and router three point three point three point three on the backup link. State: Full.", '03-neighbors',
           'NEIGHBORS', hl=['Full/DR', '2.2.2.2', '3.3.3.3'], where=False,
           show="Less than a minute later, r1 has two neighbors: 2.2.2.2 over the switch, and 3.3.3.3 on the backup link. State: Full."))
S.append(T("Full means their maps are identical. Here is that map, the link state database. One router entry from each of the three routers, and one network entry for each shared link.", '06-lsdb',
           None, hl=['1.1.1.1        1.1.1.1', '2.2.2.2        2.2.2.2', '3.3.3.3        3.3.3.3'], where=False,
           show="Full means their maps are identical. Here is that map, the link state database: one router entry from each of the three routers, and one network entry for each shared link."))
A("Every router runs the same shortest-path calculation on that same map. So they all agree on the best path, without anyone telling them.",
  dict(k='bullets', head='LINK STATE IN ONE LINE', items=['Everyone shares their links', 'Everyone holds the same map', 'Everyone computes the shortest path'], art='globe'))
S.append(T("And here is the result. r1 learned office B, ten dot two, via ten dot zero dot twelve dot two: r2, across the main link.", '04-ospf-routes',
           'ROUTES LEARNED BY OSPF', hl=['O>* 10.2.0.0/24 [110/20] via 10.0.12.2'],
           show="And here is the result. r1 learned office B, 10.2.0.0/24, via 10.0.12.2: r2, across the main link."))
A("Read the numbers in brackets. One hundred ten is how much the router trusts OSPF. Twenty is the path cost: ten for the main link, plus ten for office B's network.",
  dict(k='pkt', head='[110/20]', hl=[1], fields=[dict(n='110', v=['admin distance', 'trust in OSPF'], w=1.2), dict(n='20', v=['path cost', '10 + 10'], w=1.2), dict(n='VIA', v=['10.0.12.2', 'r2, main link'], w=1.2)]))
S.append(T("The kernel installed it too, marked proto ospf. That's the table that actually forwards packets.", '05-route-after',
           'IN THE KERNEL', hl=['10.2.0.0/24 nhid 14 via 10.0.12.2 dev to2 proto ospf'], where=False))
S.append(T("Same ping as before. Now it works.", '07-ping-after', 'IT WORKS', hl=['0% packet loss']))
S.append(T("And traceroute shows the path: r1, then r2 over the main link, then pcB. Three hops.", '08-trace-main', 'THE MAIN PATH', hl=['10.0.12.2']))

# ---------------- part 3
A("Part three: the quiet failure.", dict(k='chapter', n=3, title='The quiet failure', art=dict(k='shield', bad=True)))
A("Now the realistic failure. Not a cable pulled out of r1. The switch in the middle stops forwarding. Both routers still see their own port up.",
  topo('THE SWITCH STOPS FORWARDING', [['r1', 'sw', 'PING', 'drop'], ['pcA', 'r1', 'PING']], hl=['sw'], drop_sw=True))
A("Guess first: how long until traffic moves to the backup?",
  dict(k='big', head='GUESS FIRST', big='HOW MANY<br>SECONDS?', size=1, sub='both router ports stay UP', art='router'))
S.append(T("pcA pings every half second while we switch the bridge off. A hundred and twenty pings. Fifty-six answers. Sixty-four lost, half a second apart: about thirty-two seconds of nothing.", '10-ping-fail',
           'TWO PINGS A SECOND FOR A MINUTE', hl=['56 received', '53.3333% packet loss'], where=False,
           show="pcA pings every half second while we switch the bridge off. 120 pings, 56 answers. 64 lost, half a second apart: about 32 seconds of nothing."))
S.append(T("Why so long? Fifteen seconds after the failure, r1's port is still up.", '12-link-still-up', "R1'S PORT: STILL UP", hl=['UP'], where=False, W=92))
S.append(T("And r2 is still a Full neighbor. Look at the dead time: eighteen seconds left. r1 only gives up when that counter hits zero.", '13-neighbor-during',
           '15 SECONDS AFTER THE FAILURE', hl=[dead('13-neighbor-during'), 'Full/DR'], where=False))
S.append(T("The reason is in the timers: hello every ten seconds, dead after forty. With no lost light on the cable, silence is the only clue, and OSPF waits forty seconds of silence.", '09-timers',
           'THE DEFAULT TIMERS', hl=['Hello 10s, Dead 40s']))
A("The last hello had arrived a few seconds before the cut, so the forty seconds ran out about thirty-three seconds later. Until then, r1 kept sending into the dead switch.",
  dict(k='seq', head='SENDING INTO A DEAD LINK', hosts=HS3, msgs=[dict(f=0, t=1, l='ping'), dict(f=1, t=2, l='via switch', drop=1), dict(f=0, t=1, l='ping'), dict(f=1, t=2, l='via switch', drop=1, hl=1)]))
S.append(T("When the timer expires, r2 disappears from the neighbor list.", '14-neighbors-after', 'NEIGHBOR GONE', hl=['3.3.3.3'], where=False))
S.append(T("r1 recalculates on its map, and office B now goes via ten dot zero dot thirteen dot three, the backup site. Cost two hundred ten: a hundred, plus a hundred, plus ten.", '15-routes-backup',
           'THE BACKUP PATH', hl=['O>* 10.2.0.0/24 [110/210] via 10.0.13.3'],
           show="r1 recalculates on its map, and office B now goes via 10.0.13.3, the backup site. Cost 210: 100 + 100 + 10."))
S.append(T("Traceroute agrees. Four hops now, through r3.", '16-trace-backup', 'TRAFFIC REROUTED', hl=['10.0.13.3', '10.0.23.2']))
A("So the backup worked. It was just slow, because nothing told r1 the link had died.",
  topo('BACKUP PATH IN USE', [['pcA', 'r1', 'PING'], ['r1', 'r3', 'PING'], ['r3', 'r2', 'PING'], ['r2', 'pcB', 'PING']], hl=['r3'], drop_sw=True))

# ---------------- part 4
A("Part four: the fix.", dict(k='chapter', n=4, title='The fix', art='shield'))
S.append(T("We tell both routers on the main link to say hello every second, and to give up after three seconds of silence. This is r1. The same on r2, because both ends must match.", '17-tune',
           'FASTER HELLOS ON THE MAIN LINK', where=False, hold=1.2))
S.append(T("The interface now shows hello one second, dead three seconds.", '18-timers-tuned', 'NEW TIMERS', hl=['Hello 1s, Dead 3s']))
S.append(T("Switch back on, adjacency back up, and the dead time now counts down from three.", '19-neighbors-back', 'BACK TO FULL', hl=[dead('19-neighbors-back')], where=False))
S.append(T("Same failure again. Sixty pings, six lost. About three seconds instead of thirty-two.", '20-ping-fail2', 'SAME FAILURE, NEW TIMERS', hl=['54 received', '10% packet loss'], where=False))
A("Same switch, same failure, same backup path. Only the timers changed.",
  dict(k='bars', head='OUTAGE IN THIS LAB (LONGEST GAP BETWEEN REPLIES)', dec=1, sep='.', items=[dict(v=33.3, l='hello 10 / dead 40'), dict(v=3.6, l='hello 1 / dead 3', hl=True)]))
A("But hellos every second cost something on a network with hundreds of links, and three seconds is still long for voice.",
  dict(k='big', head='GOOD ENOUGH?', big='STILL<br>3 SECONDS', size=1, sub='a long time for a voice call', art='phone'))
A("Real networks often add BFD, a tiny protocol built only to detect a dead path in well under a second, and hand that news to OSPF.",
  dict(k='compare', head='HOW FAST CAN YOU NOTICE?', a=dict(t='FAST HELLOS', lines=['Seconds', 'Easy to turn on']), b=dict(t='BFD + OSPF', lines=['Under a second', 'Common in real networks']), art='shield'))

# ---------------- engineer + recap
A("What a network engineer checks.", dict(k='chapter', n=5, title='What an engineer checks', art='laptop'))
A("When a path looks wrong, check in this order. Neighbors: is every expected neighbor Full? Routes: does the route say O, and point where you expect?",
  dict(k='bullets', head='THE CHECKLIST', items=['show ip ospf neighbor → all Full?', 'show ip route ospf → right next hop?'], art='laptop'))
A("Path: does traceroute agree? And timers: do both ends of each link match?",
  dict(k='bullets', head='THE CHECKLIST', items=['show ip ospf neighbor → all Full?', 'show ip route ospf → right next hop?', 'traceroute → same path?', 'hello / dead → same on both ends?'], art='laptop'))
A("Mismatched hello or dead timers are a classic reason two routers never become neighbors at all. So when you change them, change both ends, like we did.",
  dict(k='seq', head='MISMATCHED TIMERS', hosts=[dict(t='r1', s='hello 1 / dead 3'), dict(t='r2', s='hello 10 / dead 40')],
       msgs=[dict(f=0, t=1, l='hello 1/3 → ignored', drop=1), dict(f=1, t=0, l='hello 10/40 → ignored', drop=1, hl=1)]))
A("Recap. Without a routing protocol, a router only knows its own cables.",
  dict(k='seq', head='RECAP: NO ROUTING', hosts=HS3, msgs=[dict(f=0, t=1, l='to 10.2.0.10'), dict(f=1, t=2, l='no route', drop=1, hl=1)]))
A("OSPF routers share their links, build the same map, and compute the shortest path. When a link dies quietly, the dead timer decides how long you wait.",
  dict(k='bullets', head='RECAP', items=['No routing: only directly connected networks', 'OSPF: same map, shortest path, automatic backup', 'Quiet failure: the dead timer sets the outage', 'Faster hellos or BFD shrink it'], art='router'))
A("Question for the comments: in your network, home or office, what would you rather have, a backup path that kicks in after thirty seconds, or none at all?",
  dict(k='big', head='YOUR TURN', big='30 SECONDS<br>OR NOTHING?', size=1, sub='tell me in the comments', art='q'))
A("If this lab helped, subscribe. Every episode is a real network you can rebuild yourself.",
  dict(k='big', head='PACKET SECRETS', big='SUBSCRIBE', size=1, sub='real Linux labs, real output', art='globe'))

SC = dict(channel='packet', title='How Routers Find Paths: OSPF in a Real 3-Router Lab (FRRouting)', intro_chapter='Intro', right='REAL LAB',
          speed=0.93, engine=2, seed=5,
          thumb=dict(kicker='REAL LINUX LAB', title='33 SECONDS<br>OF NOTHING', size=140, sub='OSPF FAILOVER', art='router'),
          segments=S)
json.dump(SC, open(os.path.join(H, 'script.json'), 'w'), ensure_ascii=False, indent=1)
print(len(S), 'segments', sum(len(s['say'].split()) for s in S), 'words')
