import random
import numpy as np
def genetic_algorithm(points,pop_size=100,gens=200,mut_rate=0.2):
    n=len(points)
    dist=np.linalg.norm(points[:,None]-points[None,:],axis=2)
    def fitness(ind):
        return sum(dist[ind[i],ind[(i+1)%n]] for i in range(n))
    def crossover(a,b):
        s,e=sorted(random.sample(range(n),2))
        child=[None]*n
        child[s:e]=a[s:e]
        p=[x for x in b if x not in child]
        idx=0
        for i in range(n):
            if child[i] is None:
                child[i]=p[idx]; idx+=1
        return child
    def mutate(ind):
        if random.random()<mut_rate:
            i,j=random.sample(range(n),2)
            ind[i],ind[j]=ind[j],ind[i]
    pop=[random.sample(list(range(n)),n) for _ in range(pop_size)]
    best_ind=pop[0]; best_score=fitness(best_ind)
    for _ in range(gens):
        graded=sorted(pop,key=fitness)
        if fitness(graded[0])<best_score:
            best_score=fitness(graded[0]); best_ind=graded[0]
        retain=int(pop_size*0.2)
        parents=graded[:retain]
        while len(parents)<pop_size:
            a,b=random.sample(graded[:50],2)
            child=crossover(a,b)
            mutate(child)
            parents.append(child)
        pop=parents
    tour=best_ind+[best_ind[0]]
    cost=fitness(best_ind)
    return tour,cost
