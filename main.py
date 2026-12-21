import glob
p=glob.glob('/input/*.in')[0]
data=open(p,'rb').read().replace(b'\r',b'').strip(b'\n')
out=[]
for block in data.split(b'\n\n'):
    rows=[r for r in block.split(b'\n') if r]
    if not rows: continue
    w=len(rows[0])+2
    grid=b'#'*w+b''.join(b'#'+r+b'#' for r in rows)+b'#'*w
    s=grid.find(83);t=grid.find(69)
    dist=[-1]*len(grid);dist[s]=0;q=[s];h=0
    while h<len(q):
        n=q[h];h+=1;d=dist[n]+1
        if n==t: break
        for m in (n-w,n+w,n-1,n+1):
            if dist[m]<0 and grid[m]!=35:
                dist[m]=d;q.append(m)
    out.append(str(dist[t]))
open('/output/'+p[7:-3]+'.out','w').write('\n'.join(out)+'\n')
