A = [54, 15, 32, 78, 23, 90, 48, 86, 23, 65]
SIZE = 10
for i in range(SIZE - 1):
    min_index = i
    for j in range(i + 1, SIZE):
        if A[j] < A[min_index]:
            min_index = j
    temp = A[i]
    A[i] = A[min_index]
    A[min_index] = temp
print(A)
