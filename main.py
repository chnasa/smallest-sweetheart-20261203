import json,os,re
W=re.compile('[^\W_]+').findall
D={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'company','bored':'game'}
a=os.getenv('MAKEFUN_INPUT_DIR','/input');b=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(a)if'.in'in x][0]
c=json.loads(open(a+'/'+f,'rb').read());n,o,h,m=c.values()
N=lambda s:list(dict.fromkeys(w for w in W(s)if w[0].isupper()and w!='I'))
g={w.lower()for w in W(m)if w[2:]}
r=list(dict.fromkeys(x for l in h if l[:6]=='user: 'and any(w.lower()in g for w in W(l[6:]))for x in N(l[6:])if x not in W(n)))
q=n+', '+D[o]+'! '
s=q+('I remember '+' '.join(r)+'.'if r else'I am here with you.')
if s[400:]and r:s=q+' '.join(r)+'.'
p=[l[11:]for l in h if l[:11]=='companion: ']
while p and W(s.lower())==W(p[-1].lower()):s+=' always.'
d=N(m);t=[];u='noted'
for x in d:
 y=u+' '+x
 if len(y)>100:
  if u!='noted':t.append(u)
  u='noted '+x if len(x)<95 else x
 else:u=y
if d:t.append(u)
open(b+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':s,'remember':t})+'\n')
