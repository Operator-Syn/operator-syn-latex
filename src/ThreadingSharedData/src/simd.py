import time
import threading
import random
import matplotlib.pyplot as plt

## global variables
N = 10000000
print("Initializing arrays...")
A = [random.random() for _ in range(N)]  ## array of N random numbers
B = [random.random() for _ in range(N)]  ## array of N random numbers
C = [0.0] * N                            ## array of N zeros

# These will be updated dynamically in the benchmarking loop
tn = 1
runtime = [0] * tn

def threadFunction(tid):
    """
    Parallel logic using the stride method.
    Accesses 'tn' and 'N' from the global scope as per template.
    """
    start = time.perf_counter()
    
    # The Stride Method: ensures each thread handles a unique set of indices
    for i in range(tid, N, tn):
        C[i] = A[i] + B[i]
        
    runtime[tid] = time.perf_counter() - start

def showResult():
    """Prints the individual thread performance data."""
    # Rounding for readability in the console
    formatted_runtimes = [round(r, 4) for r in runtime]
    
    # Aligning the details directly under the 'Threads' data column
    print(f"   | Thread Times: {formatted_runtimes}")
    print(f"   | Total Effort: {sum(runtime):.4f}s")
    
def driver():
    """Creates, starts, and joins threads based on the global 'tn'."""
    global runtime
    runtime = [0] * tn
    threads = []
    for i in range(tn):
        t = threading.Thread(target=threadFunction, args=(i,), name=f"Worker-{i}")
        threads.append(t)
        t.start()
    
    for t in threads:
        t.join()

def run_sequential_baseline():
    """Provides a fair local-scope baseline for speedup calculation."""
    start_seq = time.perf_counter()
    for i in range(N):
        C[i] = A[i] + B[i]
    return time.perf_counter() - start_seq

def save_table_to_svg(table_data, analysis_data, filename="benchmark_results.svg"):
    """Creates a vector-based table and analysis summary SVG with no wasted space."""
    # Calculate required height based on number of rows and analysis lines
    # roughly 0.35 inches per table row + 0.3 inches per analysis line
    calc_height = (len(table_data) * 0.4) + (len(analysis_data) * 1.2) + 1.0
    
    fig, (ax_table, ax_text) = plt.subplots(2, 1, figsize=(10, calc_height), 
                                           gridspec_kw={'height_ratios': [len(table_data), len(analysis_data) * 2]})
    ax_table.axis('off')
    ax_text.axis('off')

    # Render Table
    columns = ("Threads", "Process Time (s)", "Speedup")
    the_table = ax_table.table(cellText=table_data, colLabels=columns, loc='center', cellLoc='center')
    the_table.auto_set_font_size(False)
    the_table.set_fontsize(10)
    the_table.scale(1, 1.5)
    
    # Render Analysis Text
    analysis_text = "--- Thread Efficiency Analysis (1-8 Threads) ---\n\n"
    for count, saved_runtimes in analysis_data:
        formatted = [round(r, 4) for r in saved_runtimes]
        analysis_text += f"[{count} Threads]\n"
        analysis_text += f"   | Thread Times: {formatted}\n"
        analysis_text += f"   | Total Effort: {sum(saved_runtimes):.4f}s\n\n"
        
    ax_text.text(0, 1, analysis_text, family='monospace', fontsize=9, 
                verticalalignment='top', transform=ax_text.transAxes)
    
    # Use bbox_inches='tight' to crop all white space for LaTeX
    plt.savefig(filename, format='svg', bbox_inches='tight', pad_inches=0.1)
    plt.close()

if __name__ == "__main__":
    # --- 1. SEQUENTIAL BASELINE ---
    print("\n--- Starting Sequential Run ---")
    sequential_time = run_sequential_baseline()
    print(f"Sequential Execution Time: {sequential_time:.4f}s")

    # --- 2. BENCHMARK TABLE ---
    thread_counts = [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]
    print(f"\n{'Threads':<10} | {'Process Time':<15} | {'Speedup':<10}")
    print("-" * 40)

    table_rows = []    # Container for SVG table
    analysis_data = [] # Container for SVG text

    for count in thread_counts:
        tn = count
        C = [0.0] * N 
        start_par = time.perf_counter()
        driver()
        parallel_time = time.perf_counter() - start_par
        speedup = sequential_time / parallel_time
        
        print(f"{count:<10} | {parallel_time:<15.4f} | {speedup:.2f}x")
        
        # Capture data for SVG
        table_rows.append([str(count), f"{parallel_time:.4f}", f"{speedup:.2f}x"])
        if count <= 8:
            analysis_data.append((count, list(runtime)))

    # --- 3. FINAL ANALYSIS (Terminal) ---
    print("-" * 40)
    print("\n--- Thread Efficiency Analysis (1-8 Threads) ---")
    for count, saved_runtimes in analysis_data:
        runtime = saved_runtimes 
        print(f"[{count} Threads]")
        showResult()
    
    # --- 4. GENERATE SVG TABLE ---
    save_table_to_svg(table_rows, analysis_data)
    print(f"\n[Success] Table and analysis saved to 'benchmark_results.svg'")