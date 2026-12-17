import glob;c,=glob.glob('/input/*');a,*b=open(c);r=''.join(b);s=len(b[0]);
for o in' '*int(a.split()[-1]):p=o+s*o+r;r=''.join((f'...#{n}.....'[(p[o:][:3]+p[o+s:][:3]+p[o+s+s:][:3]).count('#')],n)[n<' ']for o,n in enumerate(r))
open(c.replace('in','out'),'w').write(r);
