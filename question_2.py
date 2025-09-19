# link : https://app.codility.com/c/run/training8A7WRV-ZYY/
# Answer:

def solution(A):
    N = len(A)
    seen = [False] * N   
    distinct_total = len(set(A))
    
    count = 0
    for i, val in enumerate(A):
        if not seen[val]:
            seen[val] = True
            count += 1
            if count == distinct_total:
                return i
