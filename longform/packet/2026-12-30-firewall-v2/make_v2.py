import json
S=json.load(open('/home/claude/packet-secrets/longform/packet/2026-12-29-x-firewall/script.json'));G=S['segments']
NO=[dict(id='laptop',t='laptop',s='192.168.1.10'),dict(id='tv',t='smart TV',s='192.168.1.50'),dict(id='router',t='home router',s='192.168.1.1'),dict(id='pi',t='home server (pi)',s='192.168.1.20')]
for g in G:
    c=g['card']
    if c['k']=='term':
        w={'pi$':'pi','tv$':'tv','laptop$':'laptop'}[c['prompt']]; c.pop('fs',None)
        if max(map(len,c['out']+[c['cmd']+'      ']))<=78: c['where']=dict(on=w,nodes=NO)
    if c['k']=='topo' : c['pkts']=[]
H=[dict(t='Pi',s='192.168.1.20'),dict(t='Home router',s='192.168.1.1'),dict(t='Update server',s='198.51.100.80')]
def A(i,a): G[i]['card']['art']=a
G[0]['card']['art']='shield';A(2,'laptop')
for i,a in {3:'router',9:'globe',17:'shield',25:dict(k='shield',bad=True),36:'shield',49:'lock',53:'laptop',8:'phone',7:'server',16:'server',18:'lock',20:'shield',24:dict(k='shield',bad=True),29:'globe',38:'server',48:'router',60:'laptop',61:dict(k='lock',open=True),62:'shield',64:'router',65:'globe',1:'router'}.items(): A(i,a)
G[8]['card'].update(big='THE DEVICE<br>NEXT DOOR',art=dict(k='shield',bad=True))
G[2]['card'].update(big='REAL OUTPUT<br>ONLY',size=1)
G[38]['card']['big']='THE KERNEL<br>REMEMBERS';G[60]['card']['big']='UFW ·<br>FIREWALLD';G[61]['card']['big']='ALLOW SSH<br>FIRST';G[64]['card']['big']='WHICH DEVICE<br>FIRST?'
P=lambda i,p:G[i]['card'].__setitem__('pkts',p)
P(4,[['laptop','router','DATA'],['router','pi','DATA']]);P(5,[['laptop','router','DATA'],['tv','router','DATA']]);P(6,[['pi','router','GET'],['router','net','GET'],['net','router','DATA'],['router','pi','DATA']])
P(63,[['net','router','DATA'],['router','pi','DATA'],['tv','router','SYN'],['router','pi','SYN','drop']])
G[30]['card']=dict(k='seq',head='What is being dropped?',hosts=H,msgs=[dict(f=0,t=2,l='request: allowed out'),dict(f=2,t=0,l='reply: ?',hl=1)])
G[33]['card']=dict(k='seq',head='The reply is dropped',hosts=H,msgs=[dict(f=0,t=2,l='SYN  to port 80'),dict(f=2,t=1,l='SYN-ACK  from port 80',hl=1),dict(f=1,t=0,l='no rule → DROP',drop=1)])
G[35]['card']=dict(k='pkt',head='A reply is also input',hl=[1,2],fields=[dict(n='ETHERNET',v=['router → pi']),dict(n='IP',v=['198.51.100.80','→ 192.168.1.20'],w=1.5),dict(n='TCP',v=['port 80','→ random port'],w=1.4),dict(n='FLAGS',v=['SYN, ACK'])])
G[39]['card']=dict(k='seq',head='UDP: a question and its answer',hosts=[dict(t='Pi',s='192.168.1.20'),dict(t='Router DNS',s='192.168.1.1')],msgs=[dict(f=0,t=1,l='DNS question (UDP 53)'),dict(f=1,t=0,l='DNS answer = same conversation',hl=1)])
G[44]['card']=dict(k='seq',head='The reply matches the table',hosts=H,msgs=[dict(f=0,t=2,l='SYN: written into conntrack'),dict(f=2,t=0,l='SYN-ACK: ESTABLISHED → ACCEPT',hl=1)])
G[14]['card'],G[15]['card']=G[14]['card'],G[15]['card']
G[50]['card'].update(art=None);G[7]['card']['head']='THE PARTS'
for i in (54,55,56,57,59): A(i,'laptop' if i!=59 else 'shield')
S['thumb']=dict(kicker='REAL LINUX LAB',title='WHY DO<br>REPLIES<br>GET IN?',size=170,sub='HOME FIREWALL',art='shield')
S['engine']=2;S['seed']=1
json.dump(S,open('/tmp/fv2/script.json','w'),ensure_ascii=False,indent=1)
