def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j:
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid
        else:
            j = mid - 1
    return -1
