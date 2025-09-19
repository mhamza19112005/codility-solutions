# link : https://app.codility.com/c/run/training898MJW-UCY/
# Answer:

def solution(A):
    A = [abs(x) for x in A]
    total = sum(A)
    half = total // 2
    
    possible = 1  
    for num in A:
        possible |= (possible << num)
    
    for target in range(half, -1, -1):
        if (possible >> target) & 1:
            return total - 2 * target
    return 0
