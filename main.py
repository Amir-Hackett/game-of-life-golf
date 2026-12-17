import glob;f,=glob.glob('/input/*');_,_,T,*g=open(f).read().split();w=len(g[0])+1;s='\n'.join(g)
for _ in range(int(T)):p='.'*w+s+'.'*w;s=''.join(c if c<'#'else'.#'[''.join(p[k+d:k+d+3]for d in(0,w,w+w)).count('#')-3in(0,c<'.')]for k,c in enumerate(s,-1))
open(f.replace('in','out'),'w').write(s)
