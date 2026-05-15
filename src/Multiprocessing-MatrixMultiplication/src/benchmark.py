import os
import matplotlib.pyplot as plt
from matrix_ops import generate_matrices, sequential_matmul, parallel_matmul

def create_table(results_list, title, num_threads, sizes):
    # results_list is a list of rows, where each row is: 
    # [size, seq, par, speedup, t0, t1... tN]
    
    fig, ax = plt.subplots(figsize=(12, 10)) # Vertical orientation
    ax.axis('tight')
    ax.axis('off')
    
    # Define Column Headers (Matrix Sizes)
    col_labels = [f"{s}x{s}" for s in sizes]
    
    # Define Row Headers
    row_labels = ["Sequential (s)", "Parallel (s)", "Speedup (x)"] + [f"Core {i} (s)" for i in range(num_threads)]
    
    # Construct the data matrix for the table (Transposing the results)
    table_data = []
    for i in range(len(row_labels)):
        row_data = []
        for res in results_list:
            # res[0] is the size string, res[1:] are the values
            # We skip the size string and take the corresponding metric for each size
            row_data.append(res[i+1]) 
        table_data.append(row_data)

    table = ax.table(
        cellText=table_data, 
        rowLabels=row_labels, 
        colLabels=col_labels, 
        loc='center', 
        cellLoc='center'
    )
    
    # Styling
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.8)
    
    # Bold the headers
    for (row, col), cell in table.get_celld().items():
        if row == 0 or col == -1:
            cell.set_text_props(weight='bold')

    plt.title(f"{title} (Threads/Cores: {num_threads})", pad=40, fontweight='bold', fontsize=14)
    plt.tight_layout()
    
    # --- AUTOMATIC SAVING LOGIC ---
    # Create a safe filename by replacing spaces and colons
    safe_title = title.replace(" ", "_").replace(":", "")
    filename = f"{safe_title}_{num_threads}_threads.png"
    
    # Save the figure in high resolution (300 dpi is standard for academic reports)
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"\n  [+] Plot automatically saved as: {filename}")
    
    # Close the figure to free memory and allow the script to continue immediately
    plt.close(fig)

def run_experiment(sizes, thread_count, table_label):
    results = []
    print(f"\n--- Running {table_label} with {thread_count} threads ---")
    
    for size in sizes:
        print(f"\nTesting {size}x{size}...")
        A, B = generate_matrices(size, size, size)
        
        _, seq_time = sequential_matmul(A, B)
        # t_runtimes contains the individual time each core spent calculating
        _, par_time, t_runtimes = parallel_matmul(A, B, thread_count)
        
        speedup = seq_time / par_time if par_time > 0 else 0
        
        # Display the individual core runtimes in terminal
        print(f"  Individual Core Runtimes:")
        for idx, r_time in enumerate(t_runtimes):
            print(f"    Core {idx}: {r_time:.4f}s")
            
        print(f"  Summary -> Seq: {seq_time:.4f}s | Par: {par_time:.4f}s | Speedup: {speedup:.2f}x")
        
        # Prepare data for transpose (numerical values only for easy mapping)
        row = [
            f"{size}x{size}", 
            f"{seq_time:.4f}", 
            f"{par_time:.4f}", 
            f"{speedup:.2f}",
        ] + [f"{r:.4f}" for r in t_runtimes]
        
        results.append(row)
        
    create_table(results, table_label, thread_count, sizes)

if __name__ == "__main__":
    # Dynamically detect hardware capability (e.g., your 12th Gen Intel cores)
    cpu_cores = os.cpu_count()
    
    # Benchmarking sizes - update to [1000, 2000, 3000, 4000, 5000] if ready for the big test
    matrix_sizes = [1000, 2000, 3000, 4000, 5000]
    
    # Table 1: Initial detected thread count
    run_experiment(matrix_sizes, cpu_cores // 2, "Table 1: Sequential vs Parallel — Initial Thread Count Runtimes")
    
    # Table 2: Double the number of threads
    run_experiment(matrix_sizes, cpu_cores, "Table 2: Sequential vs Parallel — Doubled Thread Count Runtimes")