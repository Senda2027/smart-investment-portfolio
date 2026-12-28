from collections import defaultdict

def positions(rows):
    return [{**r, 'invested':r['qty']*r['cost'], 'value':r['qty']*r['price']} for r in rows]

def summary(rows):
    p=positions(rows)
    cost=sum(x['invested'] for x in p)
    value=sum(x['value'] for x in p)
    return cost,value,value-cost,100*(value/cost-1) if cost else 0

def allocation(rows):
    d=defaultdict(float)
    for x in positions(rows): d[x['category']]+=x['value']
    return dict(d)

def concentration(rows):
    p=positions(rows);total=sum(x['value'] for x in p)
    if not total:return None,0
    x=max(p,key=lambda a:a['value'])
    return x['name'],100*x['value']/total

def simulate(initial,monthly,annual,years):
    if initial<0 or monthly<0 or annual<=-100 or not 1<=years<=50:raise ValueError('Invalid inputs')
    rate=(1+annual/100)**(1/12)-1
    balance=float(initial);out=[(0,balance,initial)]
    for m in range(1,years*12+1):
        balance=balance*(1+rate)+monthly
        out.append((m, balance, initial+m*monthly))
    return out
