import glob;c,=glob.glob('/input/*');a,*b=open(c);v=len(b[0]);r=''.join(b);
for i in range(int(a.split()[-1])):s=v*'.'+r;r=''.join(('.#'[(s[i:i+3]+s[i+v:i+v+3]+s[i+v+v:i+v+v+3]).count('#')-3in(0,n<'.')],n)[n<'#']for i,n in enumerate(r,-1))
open(c.replace('in','out'),'w').write(r)
