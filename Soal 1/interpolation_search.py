def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:          # perbaikan 1: K harus di dalam rentang
        if A[j] == A[i]:                         # perbaikan 2: cegah pembagian nol
            mid = i
        else:
            mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1                          # perbaikan 3: mid dibuang dari rentang
        else:
            j = mid - 1
    return -1
