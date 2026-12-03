import os,json,re,sys,glob
F=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in F(s)if w!='I'and w[0].isupper()]
M=dict(hap='yay',sad='hug',tir='rest',anx='calm',ang='vent',exc='eager',lon='friend',bor='game')
i,o=(sys.argv[1:]+[0,0])[:2]
if o==0:
 d=os.getenv('MAKEFUN_INPUT_DIR','/input');e=os.getenv('MAKEFUN_OUTPUT_DIR','/output');i=glob.glob(d+'/*.in')[0];o=e+i[i.rfind('/'):-3]+'.out'
c=json.load(open(i));m=c['message'];h=c['history']
g={w.lower()for w in F(m)if len(w)>2}
R=[];p=''
for l in h:
 if l[0]=='u':
  t=l[6:]
  if{x.lower()for x in F(t)}&g:
   for n in N(t):
    if n not in R:R.append(n)
 else:p=l[11:]
w=M[c['mood'][:3]]
r=' '.join(['oh',c['name'],w]+R)
if p and F(r.lower())==F(p.lower()):r+=' '+w
json.dump({'reply':r,'remember':N(m)[:10]},open(o,'w'))
