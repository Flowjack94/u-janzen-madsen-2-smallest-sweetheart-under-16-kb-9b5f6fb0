import json,os,re
W=re.compile(r"\w+").findall
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
f=os.listdir('/input')[0]
d=json.load(open('/input/'+f));n=d['name'];m=d['message'];h=d['history']
w={x.lower()for x in W(m)if len(x)>2};r=[];c=[]
N=lambda x:x!='I'and x[0].isupper()
for l in h:
 if l[0]=='u':
  t=l[6:]
  if any(len(x)>2and x.lower()in w for x in W(t)):r+=[x for x in W(t)if N(x)and x not in r]
 else:c=[x.lower()for x in W(l[11:])]
p=n+', '+M[d['mood']]+' '+' '.join(r+['always','here','for','you'])
if[x.lower()for x in W(p)]==c:p+=' again'
open('/output/'+f[:-3]+'.out','w').write(json.dumps({'reply':p,'remember':[x for x in dict.fromkeys(W(m))if N(x)]})+'\n')
