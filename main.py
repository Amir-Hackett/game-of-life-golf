import glob;c,=glob.glob('/input/*');a,*b=open(c);p=''.join(b);v=len(b[0]);
for o in' '*int(a.split()[-1]):s=o*v+p;p=''.join(('.#'[(p[o+v:o+v+3]+s[o+v:o+v+3]+s[o:o+3]).count('#')-3in(0,n<'-')],n)[n<' ']for o,n in enumerate(p,-1))
open(c.replace('in','out'),'w').write(p);
