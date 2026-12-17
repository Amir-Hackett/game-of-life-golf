import glob;f,=glob.glob('/input/*');l,*g=open(f);w=len(g[0]);s=''.join(g)
for _ in range(int(l.split()[-1])):r='.'*w+s;s=''.join(c if c<'#'else'.#'[(r[i:i+3]+r[i+w:i+w+3]+r[i+w+w:i+w+w+3]).count('#')-3in(0,c<'.')]for i,c in enumerate(s,-1))
open(f.replace('in','out'),'w').write(s)
