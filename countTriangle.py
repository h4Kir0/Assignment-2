def solution(A):
    # Sorting the list elements the need to check if A[p] + A[r] > A[q] & A[q] + A[r] > A[p]
    A.sort()

    lenA = len(A)
    count = 0

    # Using the catapiller method with two loops and a pointer
    for p in range(lenA-2):
        r = p+2
        for q in range(p+1,lenA-1):
            while r < lenA and A[p] + A[q] > A[r]:
                r += 1
            count += r - (q+1)

    return count

