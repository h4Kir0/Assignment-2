def solution(A):
    A.sort()
    mins = 2*abs(A[0])

    i = 0
    j = len(A)-1
    while i <= j:
        I = abs(A[i])
        J = abs(A[j])
        mins = min(mins,abs(A[i]+A[j]))
        
        # This string of conditial is for minimizing the sum: A[i] + A[j]
        if I > J:
            i += 1
        elif I < J:
            j -= 1
        elif i != j:
            return 0
        else:
            break

    return mins