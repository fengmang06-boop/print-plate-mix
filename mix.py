"""Fill an order exactly by default. Costs are per full plate in cents."""
import argparse

def _validate(order,plates):
    if (type(order) is not int or not 1<=order<=10000 or not 1<=len(plates)<=32
            or any(type(n) is not int or type(c) is not int or n<=0 or c<=0 for n,c in plates)):
        raise ValueError("Use 1-10000 units and 1-32 positive integer layouts")

def _table(plates,limit):
    best=[(0,0,-1)]
    for target in range(1,limit+1):
        options=[]
        for i,(n,c) in enumerate(plates):
            if target<n or best[target-n] is None: continue
            cost,jobs,_=best[target-n]
            options.append((cost+c,jobs+1,i))
        best.append(min(options) if options else None)
    return best

def plate_options(order,plates):
    """Return (exact solution or None, alternatives for a revised order)."""
    _validate(order,plates)
    limit=min(10000,order+min(n for n,_ in plates)-1)
    best=_table(plates,limit)
    if best[order]:
        return _plan(order,plates,best),[]
    choices=[next((q for q in seq if best[q]),None)
             for seq in (range(order-1,0,-1),range(order+1,limit+1))]
    return None,[(n,*_plan(n,plates,best)) for n in choices if n]

def bounded_plan(order,plates,max_extra=0):
    """Return (made, cents, runs by layout) or None. Only order units are sold."""
    _validate(order,plates)
    if type(max_extra) is not int or not 0<=max_extra<=10000:
        raise ValueError("Use an integer from 0 to 10000 for --max-extra")
    limit=order+max_extra
    best=_table(plates,limit)
    # For equal costs, keep the fewest spares, then run the fewest plates.
    made=min((q for q in range(order,limit+1) if best[q]),
             key=lambda q:(best[q][0],q),default=None)
    return None if made is None else (made,*_plan(made,plates,best))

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
    p=argparse.ArgumentParser(description=__doc__,allow_abbrev=False)
    p.add_argument("--max-extra",type=int,default=0,metavar="N",
                   help="allow up to N unsold spares kept by the shop (0-10000, default 0)")
    p.add_argument("order",type=int)
    p.add_argument("layouts",nargs="+",help="finished parts per plate:cost in cents")
    args=p.parse_args()
    try:
        plates=[tuple(map(int,item.split(":"))) for item in args.layouts]
        result,alternatives=plate_options(args.order,plates)
        if args.max_extra:
            plan=bounded_plan(args.order,plates,args.max_extra)
            if plan is None:
                p.error(f"Cannot fill {args.order} with up to {args.max_extra} spares. Try a single-part layout.")
            made,total,counts=plan
            print(f"Deliver {args.order} | Print {made} | Spares kept by shop: {made-args.order}")
            print(f"Production cost per delivered part, rounded up: {(total+args.order-1)//args.order} cents")
            if result is None:
                print("Exact fill unavailable with these layouts.")
            else:
                print(f"Exact fill: {result[0]} cents | Savings: {result[0]-total} cents")
            result=total,counts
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
