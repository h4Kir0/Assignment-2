def solution(A):
    A.sort()
    # The maximum product in a sorted list is either the product of the first two and the last element, or the product of the last three element.
    return max(A[0]*A[1]*A[-1], A[-1]*A[-2]*A[-3])