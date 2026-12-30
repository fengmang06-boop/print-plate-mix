"""Exact order fill from units:cost pairs. Costs are per full plate in cents."""
import argparse

def solve(order,plates):
    if not 1<=order<=10000 or not 1<=len(plates)<=32 or any(n<=0 or c<=0 for n,c in plates):
        raise ValueError("Use 1-10000 units and 1-32 positive integer layouts")
    best=[(0,0,-1)]+[None]*order
    for target in range(1,order+1):
        options=[]
        for i,(n,c) in enumerate(plates):
            if target<n or best[target-n] is None: continue
            cost,jobs,_=best[target-n]
            options.append((cost+c,jobs+1,i))
        if options: best[target]=min(options)
    if best[order] is None: return None
    counts=[0]*len(plates)
    pos=order
    while pos:
        i=best[pos][2]
        counts[i]+=1
        pos-=plates[i][0]
    return best[order][0],counts

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("order",type=int)
    p.add_argument("layouts",nargs="+",help="finished parts per plate:cost in cents")
    args=p.parse_args()
    try:
        plates=[tuple(map(int,item.split(":"))) for item in args.layouts]
        result=solve(args.order,plates)
    except ValueError as e:
        p.error(str(e))
    if result is None: p.error("No exact fill. Add another layout.")
    total,counts=result
    print(" + ".join(f"{c} x {n}-up" for c,(n,_) in zip(counts,plates) if c))
    print(f"Production cost: {total} cents")
