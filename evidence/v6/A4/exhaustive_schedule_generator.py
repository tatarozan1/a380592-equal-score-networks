"""Every labelled original-model outcome at P=2n, using only literal fixture outcomes and elementary score/decisive-count bounds."""
def schedules(n):
    pairs=[(u,v,s) for u in range(n) for v in range(u+1,n) for s in (1,2)]
    M=len(pairs);rem=[2*(n-1)]*n;score=[0]*n;S=[]
    def dfs(i):
        if len(S)>2*n or len(S)+M-i<2*n:return
        if i==M:
            if all(a==2 for a in score):yield frozenset(S)
            return
        u,v,s=pairs[i];rem[u]-=1;rem[v]-=1
        for du,dv,edge in ((0,0,None),(2,-1,(v,u,s)),(-1,2,(u,v,s))):
            score[u]+=du;score[v]+=dv
            if -rem[u]<=2-score[u]<=2*rem[u] and -rem[v]<=2-score[v]<=2*rem[v]:
                if edge:S.append(edge)
                yield from dfs(i+1)
                if edge:S.pop()
            score[u]-=du;score[v]-=dv
        rem[u]+=1;rem[v]+=1
    yield from dfs(0)
if __name__=='__main__':
    import sys
    for n in map(int,sys.argv[1:]):print(n,sum(1 for S in schedules(n)),flush=True)
