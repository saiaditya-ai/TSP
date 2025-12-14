import numpy as np
import heapq
def a_star_tsp(points):
    n=len(points)
    dist=np.linalg.norm(points[:,None]-points[None,:],axis=2)
    def mst_cost(nodes):
        if not nodes: return 0
        nodes=list(nodes)
        vis={nodes[0]}
        cost=0
        import math
        while len(vis)<len(nodes):
            m=math.inf;arg=None
            for u in vis:
                for v in nodes:
                    if v in vis: continue
                    if dist[u,v]<m:
                        m=dist[u,v]; arg=v
            cost+=m; vis.add(arg)
        return cost
    start=(0,1<<0)
    pq=[(0,start,[0],0.0)]
    seen={}
    while pq:
        f,(cur,mask),path,g = heapq.heappop(pq)
        if (cur,mask) in seen and seen[(cur,mask)]<=g: continue
        seen[(cur,mask)]=g
        if mask==(1<<n)-1:
            total=g+dist[cur,0]
            return path+[0],total
        rem={i for i in range(n) if not (mask>>i &1)}
        for nxt in rem:
            ng=g+dist[cur,nxt]
            h=mst_cost({*rem-{nxt}})+ (0 if not rem-{nxt} else min(dist[nxt,k] for k in rem-{nxt}))
            heapq.heappush(pq,(ng+h,(nxt,mask|(1<<nxt)),path+[nxt],ng))
    return None,float('inf')
