import numpy as np
def nearest_neighbour(points):
    n=len(points)
    dist=np.linalg.norm(points[:,None]-points[None,:],axis=2)
    start=0
    tour=[start]
    visited={start}
    cur=start
    while len(tour)<n:
        nxt=int(dist[cur, list(set(range(n))-visited)].argmin())
        candidates=list(set(range(n))-visited)
        nxt=candidates[nxt]
        tour.append(nxt)
        visited.add(nxt)
        cur=nxt
    tour.append(start)
    cost=sum(dist[tour[i],tour[i+1]] for i in range(len(tour)-1))
    return tour,cost
