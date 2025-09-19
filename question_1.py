# link : https://app.codility.com/c/run/certPKCBN9NWKCNA4VDS-4J4/
# Answer:

def solution(P, Q):
    n = len(P)
    
    letters = sorted(set(P + Q))
    idx = {ch: i for i, ch in enumerate(letters)}
    m = len(letters)
    
    masks = []
    for i in range(n):
        mask = (1 << idx[P[i]]) | (1 << idx[Q[i]])
        masks.append(mask)
    
    
    best = m
    
    for subset in range(1, 1 << m):
        ok = True
        for mask in masks:
            if (subset & mask) == 0:  
                ok = False
                break
        if ok:
            best = min(best, bin(subset).count("1"))
    
    return best
