def solution(A):
    # Defining a set
    setA = set()

    # setA is used for fast membership checking
    for a in A:
        setA.add(abs(a))
    return len(setA)