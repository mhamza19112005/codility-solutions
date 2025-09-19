# link : https://app.codility.com/c/run/training7B26BY-29K/
# Answer:

def solution(A):
    N = len(A)
    L = [i - A[i] for i in range(N)]  
    R = [i + A[i] for i in range(N)]  

    L.sort()
    R.sort()

    intersections = 0
    active = 0
    j = 0

    for i in range(N):
        while j < N and R[j] < L[i]:
            active -= 1
            j += 1

        intersections += active
        if intersections > 10000000:
            return -1

        active += 1

    return intersections