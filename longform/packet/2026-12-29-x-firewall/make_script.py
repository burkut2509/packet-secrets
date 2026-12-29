"""Builds script.json for the home-firewall lab. Terminal cards are read verbatim from out/ (long lines wrapped only)."""
import json, pathlib, textwrap
EP = pathlib.Path(__file__).parent; OUT = EP / "out"
W = 84
def rd(name, drop_blank=True, W=W):
    L = []
    for l in (OUT / name).read_text().expandtabs(8).rstrip("\n").split("\n"):
        if drop_blank and not l.strip(): continue
        L += textwrap.wrap(l, W, drop_whitespace=False, break_on_hyphens=False) if len(l) > W else [l]
    return L
def term(cmd, f, prompt, head, hl=None, fs=None):
    c = {"k": "term", "cmd": cmd, "out": rd(f, W=int(W * 31 / fs) if fs else W), "prompt": prompt, "head": head}
    if fs: c["fs"] = fs
    if hl: c["hl"] = hl
    return c
NODES = [
 {"id": "laptop", "x": 260, "y": 150, "label": "your laptop", "sub": "192.168.1.10", "w": 300},
 {"id": "tv", "x": 260, "y": 450, "label": "smart TV", "sub": "192.168.1.50", "w": 300},
 {"id": "router", "x": 850, "y": 300, "label": "home router", "sub": "192.168.1.1 · DNS", "w": 340},
 {"id": "pi", "x": 850, "y": 580, "label": "home server (pi)", "sub": "192.168.1.20", "w": 360},
 {"id": "net", "x": 1450, "y": 300, "label": "update server", "sub": "198.51.100.80", "w": 330}]
LINKS = [["laptop", "router"], ["tv", "router"], ["router", "pi"], ["router", "net", "internet (NAT)"]]
def topo(head, hl=(), pkts=()): return {"k": "topo", "head": head, "nodes": NODES, "links": LINKS, "hl": list(hl), "pkts": [list(p) for p in pkts]}
def big(head, b, sub=None):
    c = {"k": "big", "head": head, "big": b}
    if sub: c["sub"] = sub
    return c
def bl(head, items, on=None):
    c = {"k": "bullets", "head": head, "items": items}
    if on is not None: c["on"] = on
    return c
def ch(n, t): return {"k": "chapter", "n": n, "title": t}
SCAN = "for p in 22 80 5432; do nc -zv -w 2 192.168.1.20 $p; done"
SCAN2 = "for p in 22 5432; do nc -zv -w 2 192.168.1.20 $p; done"
S = []
def s(say, card, show=None):
    d = {"say": say, "card": card}
    if show: d["show"] = show
    if card["k"] == "term": d["hold"] = 1.0  # time to read the real output
    S.append(d)

# ---------------- hook
s("A firewall that blocks everything coming in should also block the answers to your own downloads. So why doesn't it?",
  {"k": "title", "kicker": "PACKET SECRETS · LAB", "title": "Build a Home<br>Firewall", "sub": "allow, drop, and why replies still get in"})
s("Today we build one on a small home server, break it on purpose, and fix it with one line that every real firewall depends on.",
  bl("TODAY", ["Find what is open", "Allow only what we need", "Break it (the classic mistake)", "Fix it: stateful firewall"]))
s("Everything you see on screen comes from a real Linux lab. No simulator, and no output typed by hand.", big("RULE", "REAL OUTPUT ONLY", "Linux network namespaces · iptables · conntrack"))

# ---------------- 1 lab
s("Part one: the lab.", ch(1, "The lab"))
s("Here is the house. A home router in the middle, with a small home server below it. Think of a Raspberry Pi with your photo gallery on it.", topo("THE HOUSE", ["pi"]))
s("On the left are two devices on the same network: your laptop, and a smart TV.", topo("THE HOUSE", ["laptop", "tv"]))
s("And on the right, out on the internet, an update server that the Pi downloads from.", topo("THE HOUSE", ["net"]))
s("Each box is a Linux network namespace, a separate network stack, just like a separate machine. The internet addresses come from ranges reserved for documentation.",
  bl("THE PARTS", ["Boxes = network namespaces", "Home switch = Linux bridge", "Router = NAT + small DNS server", "Firewall = iptables on the Pi"]))
s("Why worry about the TV? Because cheap smart devices rarely get security updates. If one gets taken over, it sits inside your network, right next to your server.",
  big("THE THREAT", "THE DEVICE NEXT DOOR", "not every attack comes from the internet"))

# ---------------- 2 what is open
s("Part two: what is open?", ch(2, "What is open?"))
s("First, let's ask the Pi which ports are listening for connections.", term("ss -ltn", "01_ss.txt", "pi$", "LISTENING PORTS"))
s("Three ports. Eighty is the web page for the photo gallery. Twenty two stands in for SSH, the remote login. And fifty four thirty two stands in for a database.",
  term("ss -ltn", "01_ss.txt", "pi$", "LISTENING PORTS", ["0.0.0.0:80", "0.0.0.0:22", "0.0.0.0:5432"]),
  "Three ports. 80 is the photo gallery web page. 22 stands in for SSH (remote login). 5432 stands in for a database.")
s("And notice the address in front of each one: zero dot zero dot zero dot zero. That means listen on every interface, for anyone.",
  term("ss -ltn", "01_ss.txt", "pi$", "LISTENING ON EVERYTHING", ["0.0.0.0"]), "Notice the address: 0.0.0.0 means listen on every interface, for anyone.")
s("Is there a firewall? The rule list is empty, and every policy says accept.", term("iptables -S", "01_rules_empty.txt", "pi$", "FIREWALL RULES", ["ACCEPT"]))
s("So let's play the smart TV and try to connect to each port.", term(SCAN, "01_tv_scan.txt", "tv$", "THE TV TRIES EVERY PORT"))
s("All three succeed. The TV can reach the login and the database, not just the photo gallery.", term(SCAN, "01_tv_scan.txt", "tv$", "THE TV TRIES EVERY PORT", ["succeeded!"]))
s("That's the problem we're fixing. Nothing on this network has a reason to talk to the database, and only the laptop should log in.",
  bl("WHAT WE WANT", ["Web (80): anyone at home", "SSH (22): only the laptop", "Database (5432): nobody from outside"]))

# ---------------- 3 allow list
s("Part three: an allow list.", ch(3, "An allow list"))
s("A good firewall starts from no, and then says yes to a short list. In iptables, incoming packets for the Pi itself go through the INPUT chain.",
  big("THE IDEA", "DEFAULT DENY", "say no to everything, then allow a short list"))
s("Here are our rules. Allow the loopback interface. Allow port eighty from the home network. Allow port twenty two only from the laptop. And then set the policy to drop.",
  term("iptables -S INPUT", "02_rules.txt", "pi$", "THE FIRST RULES", ["-P INPUT DROP", "--dport 80", "--dport 22"]),
  "Our rules: allow loopback, allow port 80 from the home network, allow port 22 only from the laptop, and set the policy to DROP.")
s("The rules are checked from top to bottom, and the first match wins. If nothing matches, the policy decides, and the policy is drop.",
  bl("HOW IT IS READ", ["Top to bottom", "First match wins", "No match → policy (DROP)"]))
s("Let's try the TV again.", term(SCAN, "02_tv_scan.txt", "tv$", "THE TV, AFTER THE RULES"))
s("The web page still works. SSH and the database now time out. The TV gets no answer at all.",
  term(SCAN, "02_tv_scan.txt", "tv$", "THE TV, AFTER THE RULES", ["timed out", "succeeded!"]))
s("And the laptop? It can log in and see the web page, and like everyone else, it can't touch the database.",
  term(SCAN, "02_laptop_scan.txt", "laptop$", "THE LAPTOP", ["port [tcp/ssh] succeeded!", "timed out"]))
s("It looks perfect. Exactly what we wanted. But there is a problem hiding in these four lines.", big("LOOKS DONE", "BUT…"))

# ---------------- 4 the classic mistake
s("Part four: the classic mistake.", ch(4, "The classic mistake"))
s("The Pi itself needs to check for updates. First it asks the router's DNS server for the address of updates dot example.",
  term("dig +time=2 +tries=1 updates.example", "03_pi_dig_broken.txt", "pi$", "THE PI LOOKS UP A NAME"), "First it asks the router's DNS server for the address of updates.example.")
s("Timed out. No servers could be reached. The router is right there, one hop away.",
  term("dig +time=2 +tries=1 updates.example", "03_pi_dig_broken.txt", "pi$", "DNS IS BROKEN", ["timed out", "no servers could be reached"]))
s("Maybe it's just DNS. Let's skip the name and download the update list straight from the IP address.",
  term("time curl -sS -m 4 http://198.51.100.80/updates.txt", "03_pi_curl_broken.txt", "pi$", "DOWNLOAD BY IP", ["timed out"]))
s("Same thing: the connection times out after four seconds. The Pi can't reach the internet at all.", big("SYMPTOM", "NOTHING WORKS", "DNS and HTTP both time out"))
s("Here's the trick question. We only wrote rules for incoming packets. Outgoing traffic is still allowed. So what is being dropped?",
  topo("WHAT IS DROPPED?", ["pi", "net"], [["pi", "router", "SYN"], ["router", "net", "SYN"]]))
s("Let's capture on the Pi's interface while it tries again, and only show packets coming back from the update server.",
  term("tcpdump -n -i eth0 -c 2 'tcp port 80 and src host 198.51.100.80'", "03_tcpdump_replies.txt", "pi$", "CAPTURE ON THE PI"))
s("There they are. The server answers with S dot, that's SYN ACK: yes, let's talk. The reply makes it all the way to the Pi's network card.",
  term("tcpdump -n -i eth0 -c 2 'tcp port 80 and src host 198.51.100.80'", "03_tcpdump_replies.txt", "pi$", "THE REPLIES ARRIVE", ["Flags [S.]", "198.51.100.80.80 > 192.168.1.20"]),
  "There they are. The server answers with [S.], that's SYN-ACK: yes, let's talk. The reply reaches the Pi's network card.")
s("And then the firewall throws it away. The reply comes from port eighty on the internet, to a random port on the Pi. No rule allows that, so the policy drops it.",
  topo("THE REPLY IS DROPPED", ["net", "pi"], [["net", "router", "SYN-ACK"], ["router", "pi", "DROP"]]))
s("The counters prove it. The policy line shows the packets that matched no rule and were dropped. Among them, our DNS answers and these replies.",
  term("iptables -L INPUT -v -n", "03_counters_broken.txt", "pi$", "THE COUNTERS", ["policy DROP 12 packets"], fs=24))
s("To a simple filter, a reply is just another incoming packet. It doesn't remember that the Pi asked for it.", big("THE LESSON", "A REPLY IS ALSO INPUT"))

# ---------------- 5 stateful
s("Part five: the stateful fix.", ch(5, "The stateful fix"))
s("The fix is one rule at the top: accept any packet that belongs to a connection that is already established, or related to one.",
  term("iptables -S INPUT", "04_rules_stateful.txt", "pi$", "ONE NEW RULE", ["--ctstate RELATED,ESTABLISHED -j ACCEPT"]))
s("The Linux kernel keeps a table of every connection it has seen. It's called connection tracking, or conntrack. When the Pi sends a request, the kernel writes it down.",
  big("CONNTRACK", "THE KERNEL REMEMBERS", "every connection, both directions"))
s("Wait, DNS uses UDP, and UDP has no connections at all. Conntrack tracks it anyway: a question and the answer that comes back within a short time are treated as one conversation.",
  big("WHAT ABOUT UDP?", "TRACKED TOO", "a question + its answer = one conversation"))
s("Now DNS answers again.", term("dig +time=2 +tries=1 +noall +answer updates.example", "04_pi_dig.txt", "pi$", "DNS WORKS", ["198.51.100.80"]))
s("And the update list downloads, this time by name.", term("curl -sS -m 4 http://updates.example/updates.txt", "04_pi_curl.txt", "pi$", "DOWNLOAD WORKS", ["update list v42"]))
s("Let's look inside the table while a connection is open.", term("conntrack -L -p tcp --dport 80", "04_conntrack.txt", "pi$", "THE CONNECTION TABLE"))
s("Each entry is written twice: the original direction, from the Pi to the server, and the reply direction, from the server back to the Pi.",
  term("conntrack -L -p tcp --dport 80", "04_conntrack.txt", "pi$", "BOTH DIRECTIONS", ["src=192.168.1.20 dst=198.51.100.80", "src=198.51.100.80 dst=192.168.1.20"]))
s("When a packet arrives that matches the reply direction, it is part of an established connection, and our first rule lets it in.",
  term("conntrack -L -p tcp --dport 80", "04_conntrack.txt", "pi$", "ESTABLISHED", ["ESTABLISHED"]))
s("The other entry is a finished download, waiting in TIME WAIT before it is forgotten.",
  term("conntrack -L -p tcp --dport 80", "04_conntrack.txt", "pi$", "FINISHED", ["TIME_WAIT"]), "The other entry is a finished download, waiting in TIME_WAIT before it is forgotten.")
s("Does this open a hole for the TV? No. The TV starting a new connection is not established, so it still hits the drop.",
  term(SCAN2, "04_tv_scan.txt", "tv$", "THE TV, AFTER THE FIX", ["timed out"]))
s("That's what stateful means. Replies to what you asked for come in. New conversations need a rule.",
  {"k": "compare", "head": "STATEFUL FIREWALL", "a": {"t": "ALLOWED", "lines": ["Replies to the Pi's requests", "Web from home (rule)", "SSH from the laptop (rule)"]},
   "b": {"t": "DROPPED", "lines": ["New connections without a rule", "The TV to SSH or the database"]}})
s("Your home router does the same thing for the whole house. That's why your downloads work, while strangers on the internet can't open connections to your laptop.",
  big("IN YOUR ROUTER", "SAME IDEA", "replies in, unsolicited connections out"))

# ---------------- 6 drop vs reject
s("Part six: drop or reject?", ch(6, "Drop or reject?"))
s("There are two ways to say no. Drop throws the packet away silently. The TV waits for the full timeout, here three seconds.",
  term("time nc -zv -w 3 192.168.1.20 5432", "05_drop_time.txt", "tv$", "DROP", ["timed out", "real\t0m3.005s".expandtabs(8)]))
s("Reject answers immediately with a reset. Connection refused, in two milliseconds.",
  term("time nc -zv -w 3 192.168.1.20 5432", "05_reject_time.txt", "tv$", "REJECT", ["Connection refused", "real\t0m0.002s".expandtabs(8)]))
s("Reject is friendlier for your own network, because broken things fail fast. Drop gives a scanner less to work with, and that's why it is the usual choice facing the internet.",
  {"k": "compare", "head": "WHICH ONE?", "a": {"t": "DROP", "lines": ["Silent, sender waits", "Less information for scanners", "Common facing the internet"]},
   "b": {"t": "REJECT", "lines": ["Instant 'refused'", "Faster troubleshooting", "Fine inside your own network"]}})

# ---------------- 7 checklist
s("Part seven: what a network engineer checks.", ch(7, "The engineer's checklist"))
CL = ["What is listening? (ss -ltn)", "What are the rules, in order?", "Is ESTABLISHED,RELATED near the top?", "Which counters go up?", "Test from the right place"]
s("When someone says the firewall broke something, here's the order I check things in.", bl("WHEN \"THE FIREWALL BROKE IT\"", CL, 0))
s("First, what is actually listening? You can't protect a port you don't know is open.", bl("WHEN \"THE FIREWALL BROKE IT\"", CL, 1))
s("Second and third: read the rules in order, and make sure the established rule is near the top. Missing it is the classic mistake we just made.", bl("WHEN \"THE FIREWALL BROKE IT\"", CL, 3))
s("Fourth: watch the counters. Run the test, list the rules again, and see which line counted your packets.", bl("WHEN \"THE FIREWALL BROKE IT\"", CL, 4))
s("Here are the final counters. The established rule has counted the replies it let in, and the policy line shows what was dropped.",
  term("iptables -L INPUT -v -n --line-numbers", "06_counters.txt", "pi$", "FINAL COUNTERS", ["ctstate RELATED,ESTABLISHED", "policy DROP 28 packets"], fs=22))
s("And fifth: test from the right place. A rule that works from the laptop can still block the TV, and that might be exactly what you want.", bl("WHEN \"THE FIREWALL BROKE IT\"", CL, 5))
s("Tools like ufw on Ubuntu or firewalld write rules like these for you. Underneath, it's the same kernel, the same chains and the same connection tracking.",
  big("EVERYDAY TOOLS", "UFW · FIREWALLD", "same kernel, same connection tracking underneath"))
s("One more practical tip: when you set a drop policy on a remote server, add the SSH rule first. Otherwise the next packet that gets dropped is your own login.",
  big("PRO TIP", "ALLOW SSH FIRST", "or you lock yourself out"))

# ---------------- recap
s("So, the recap. Start from no, allow a short list, and always let established replies back in.",
  bl("RECAP", ["Default policy: DROP", "Allow only what you need", "ESTABLISHED,RELATED: replies get in", "DROP is silent, REJECT is fast"]))
s("Four lines on a little home server, and the same idea runs in every home router and every cloud firewall.", topo("THE WHOLE HOUSE", ["pi", "router"]))
s("Which device in your home would you put behind its own firewall first? Tell me in the comments.", big("YOUR CALL", "WHICH DEVICE FIRST?", "tell me in the comments"))
s("And subscribe to Packet Secrets for a new lab every couple of days.", big("PACKET SECRETS", "SUBSCRIBE", "a new lab every couple of days"))

D = {"channel": "packet", "title": "Home Firewall From Scratch: Why Replies Get In (Real Linux Lab)", "intro_chapter": "Intro", "right": "REAL LAB", "speed": 0.93,
     "thumb": {"kicker": "REAL LINUX LAB", "title": "FIREWALL:<br>WHY<br>REPLIES<br>GET IN", "sub": "Packet Secrets", "right": "NEW         DROP\nESTABLISHED ACCEPT", "rsize": 44, "size": 104},
     "segments": S}
(EP / "script.json").write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n")
print(len(S), "segments", sum(len(x["say"].split()) for x in S), "words")
