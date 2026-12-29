import re,sys
G=sys.argv[1]
def outside_code(t,fn):
    return fn(t)
cnt={}
def rep(s,a,b,n=None):
    c=s.count(a); 
    if n is not None: assert c==n,(a,c)
    cnt[a]=c; return s.replace(a,b)
# U-N4.10
f=G+'/U-N4.10.md'; t=open(f).read()
t=outside_code(t,lambda s: rep(s,' (`PA:L239`)','<!-- etapa 6: PA:L239 -->',1))
open(f,'w').write(t)
# U-N4.7
f=G+'/U-N4.7.md'; t=open(f).read()
def fx(s):
    s=rep(s,'esencial (`PA:L309`)<!-- etapa 6: ART:L850 -->','esencial<!-- etapa 6: PA:L309; ART:L850 -->',1)
    s=rep(s,'(tarea T8, `PA:L309`)','(tarea T8)<!-- etapa 6: PA:L309 -->',1)
    s=rep(s,' (`PA:L239`)','<!-- etapa 6: PA:L239 -->',1)
    s=rep(s,' (`PA:L309`)','<!-- etapa 6: PA:L309 -->',5)
    s=rep(s,' (`FPT:L135`)','<!-- etapa 6: FPT:L135 -->',1)
    s=rep(s,' (`FPT:L203`)','<!-- etapa 6: FPT:L203 -->',1)
    s=rep(s,' (`FPT:L991`, `L1980`)','<!-- etapa 6: FPT:L991, L1980 -->',1)
    s=rep(s,'y la fila 9 de la tabla de la parte 4.','y la tabla de la parte 4.',1)
    s=rep(s,'*Pista:* la fila 6 de la tabla, y cómo','*Pista:* la tabla de la parte 4, y cómo',1)
    return s
t=outside_code(t,fx); open(f,'w').write(t)
# pistas debajo, con ancla de su tema
for name,pat in [('U-N4.7',r't-n4-7-\d'),('U-N4.8',r't-n4-8-\d')]:
    f=G+f'/{name}.md'; L=open(f).read().split('\n'); cur=None; n=0; incode=False
    for i,l in enumerate(L):
        if l.startswith('```'): incode=not incode
        m=re.search(r'<a id="('+pat+r')"></a>',l)
        if m: cur=m.group(1)
        if not incode and l.startswith('- ') and ' *Pista:* ' in l:
            q,p=l.split(' *Pista:* ',1)
            tid=cur.upper().replace('T-N','T-N').replace('-',  '.')  # t-n4-7-1 -> T.N4.7.1
            tid='T-N'+cur[3:].replace('-','.')
            L[i]=q+'\n  *Pista:* ['+tid+'](#'+cur+'): '+p; n+=1
    open(f,'w').write('\n'.join(L)); cnt[name+' pistas']=n
print(cnt)
