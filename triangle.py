def solution(A):
    # Sorting the list eleminates the need to check if A[q] + A[r] > A[p] & A[p] + A[r] > A[q]
    A.sort()
    i = 0

    # Checking three consecutive elements to determine of a triangle can be made
    while i < len(A)-2:
        j = i+1
        k = i+2
        if A[i] + A[j] > A[k]:
            return 1
        i += 1
    return 0