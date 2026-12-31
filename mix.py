"""Exact order fill from units:cost pairs. Costs are per full plate in cents."""
import argparse

def plate_options(order,plates):
    """Return (exact solution or None, alternatives for a revised order)."""
    if (type(order) is not int or not 1<=order<=10000 or not 1<=len(plates)<=32
            or any(type(n) is not int or type(c) is not int or n<=0 or c<=0 for n,c in plates)):
        raise ValueError("Use 1-10000 units and 1-32 positive integer layouts")
    best=[(0,0,-1)]
    # The next multiple of the smallest layout is always reachable.
    limit=min(10000,order+min(n for n,_ in plates))
    below=None
    for target in range(1,limit+1):
        options=[]
        for i,(n,c) in enumerate(plates):
            if target<n or best[target-n] is None: continue
            cost,jobs,_=best[target-n]
            options.append((cost+c,jobs+1,i))
        best.append(min(options) if options else None)
        if options:
            if target==order:
                return _plan(target,plates,best),[]
            if target>order:
                break
            below=target
    choices=[below,target if target>order and best[target] else None]
    return None,[(n,*_plan(n,plates,best)) for n in choices if n]

def _plan(order,plates,best):
    counts=[0]*len(plates)
    pos=order
    while pos:
        i=best[pos][2]
        counts[i]+=1
        pos-=plates[i][0]
    return best[order][0],counts

def solve(order,plates):
    """Only return a plan that fills the requested quantity exactly."""
    return plate_options(order,plates)[0]

def summary(counts,plates):
    return " + ".join(f"{c} x {n}-up at {price} cents" for c,(n,price) in zip(counts,plates) if c)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("order",type=int)
    p.add_argument("layouts",nargs="+",help="finished parts per plate:cost in cents")
    args=p.parse_args()
    try:
        plates=[tuple(map(int,item.split(":"))) for item in args.layouts]
        result,alternatives=plate_options(args.order,plates)
    except ValueError as e:
        p.error(str(e))
    if result is None:
        message=f"No exact fill for {args.order}. Try a single-part layout."
        if alternatives:
            message+="\nOnly if the buyer approves a different quantity:"
            for n,total,counts in alternatives:
                message+=f"\n{n} parts cost {total} cents ({summary(counts,plates)})."
        p.error(message)
    total,counts=result
    print(summary(counts,plates))
    print(f"Production cost: {total} cents")
