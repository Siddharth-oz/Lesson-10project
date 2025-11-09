def multiply_direct(N, M):
    return N * M

def multiply_loop(N, M):
    result = 0
    for _ in range(M):
        result += N
    return result
N = int(input("Enter N: "))
M = int(input("Enter M: "))

print("Using 1 Iteration (direct):", multiply_direct(N, M))
print("Using N Iterations (loop): ", multiply_loop(N, M))
