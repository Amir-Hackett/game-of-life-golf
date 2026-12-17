import glob;c,=glob.glob('/input/*');a,*b=open(c);x=''.join(b);y=len(b[0]);
for i in' '*int(a.split()[-1]):s=y*i+x;x=''.join((f'...#{n}.....'[(x[i+y:][:3]+s[i+y:][:3]+s[i:][:3]).count('#')],n)[n<' ']for i,n in enumerate(x,-1))
open(c.replace('in','out'),'w').write(x);
