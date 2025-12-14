import numpy as np

def branch_and_bound(points):
    n=len(points)
    dist=np.linalg.norm(points[:,None]-points[None,:],axis=2)
    best_cost=float('inf')
    best_path=None
    def lower_bound(path,visited,cost):
        if len(path)==n:
            return cost+dist[path[-1],path[0]]
        remaining=[i for i in range(n) if i not in visited]
        if not remaining:
            return cost+dist[path[-1],path[0]]
        min_out=min(dist[path[-1],j] for j in remaining)        
        min_return=min(dist[j,path[0]] for j in remaining)        
        mst_bound=0
        for i in remaining:
            edges_in_remaining=[dist[i,j] for j in remaining if j!=i]
            edges_to_all=[dist[i,k] for k in range(n) if k!=i]
            if edges_in_remaining:
                mst_bound+=min(min(edges_in_remaining),min(edges_to_all))
            elif edges_to_all:
                mst_bound+=min(edges_to_all)
        mst_bound/=2        
        return cost+min_out+min_return+mst_bound
    def dfs(path,visited,cost):
        nonlocal best_cost,best_path
        if cost>=best_cost:
            return
        if len(path)==n:
            total=cost+dist[path[-1],path[0]]
            if total<best_cost:
                best_cost=total
                best_path=path+[path[0]]
            return        
        for nxt in range(n):
            if nxt not in visited:
                new_cost=cost+dist[path[-1],nxt]
                bound=lower_bound(path+[nxt],visited|{nxt},new_cost)
                if bound<best_cost:
                    dfs(path+[nxt],visited|{nxt},new_cost)
    dfs([0],{0},0)
    return best_path,best_cost
