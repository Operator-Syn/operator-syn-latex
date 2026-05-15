import random
import time
import multiprocessing

def generate_matrices(n, m, p):
    """Generates two random matrices A (n x p) and B (p x m)."""
    A = [[random.randint(0, 9) for _ in range(p)] for _ in range(n)]
    B = [[random.randint(0, 9) for _ in range(m)] for _ in range(p)]
    return A, B

def sequential_matmul(A, B):
    """Performs naive sequential matrix multiplication."""
    n = len(A)
    p = len(A[0])
    m = len(B[0])
    
    C = [[0] * m for _ in range(n)]
    
    start_time = time.time()
    for i in range(n):
        for j in range(m):
            for k in range(p):
                C[i][j] += A[i][k] * B[k][j] 
    end_time = time.time()
    
    return C, end_time - start_time

def mp_worker(start_row, end_row, A, B):
    """Process worker function to compute a specific chunk of the matrix."""
    n_chunk = end_row - start_row
    m = len(B[0])
    p = len(A[0])
    # Create a local result chunk for this process
    C_chunk = [[0] * m for _ in range(n_chunk)]
    
    start_time = time.time()
    for i in range(start_row, end_row):
        for j in range(m):
            for k in range(p):
                C_chunk[i - start_row][j] += A[i][k] * B[k][j]
    end_time = time.time()
    
    return C_chunk, end_time - start_time

def parallel_matmul(A, B, num_threads):
    """Performs parallel matrix multiplication using multiprocessing to bypass the GIL."""
    n = len(A)
    
    # We use a Pool to manage processes
    pool = multiprocessing.Pool(processes=num_threads)
    rows_per_thread = n // num_threads
    
    args = []
    for t in range(num_threads):
        start_row = t * rows_per_thread
        # The final thread covers any remaining rows if n is not divisible by num_threads
        end_row = n if t == num_threads - 1 else (t + 1) * rows_per_thread
        args.append((start_row, end_row, A, B))
    
    overall_start = time.time()
    
    # Map the worker function across the chunks
    results = pool.starmap(mp_worker, args)
    
    pool.close()
    pool.join()
    
    overall_end = time.time()
    
    # Reconstruct the matrix and collect runtimes
    C = []
    runtimes = []
    for chunk, duration in results:
        C.extend(chunk)
        runtimes.append(duration)
        
    # include codes to determine the overall parallel runtime
    overall_time = overall_end - overall_start
    
    return C, overall_time, runtimes