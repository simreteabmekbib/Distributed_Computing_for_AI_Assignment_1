import re
import pandas as pd

threads = {}
current_threads = None 

with open('stream_results.txt') as f:
    for line in f:
        # 1. Capture the thread count (T)
        thread_match = re.search(r'=== STREAM: (\d+)', line)
        if thread_match:
            current_threads = int(thread_match.group(1))
            if current_threads not in threads:
                threads[current_threads] = {}
        
        # 2. Capture the bandwidth (MB/s) for each operation
        if current_threads is not None and 'Rate (MB/s)' not in line:
            
            # Helper function to parse bandwidth
            def parse_bw(op, line):
                # FIX: Use raw f-string (rf) to remove SyntaxWarning for '\s'
                bw_match = re.search(rf'{op}:\s+([\d.]+)', line)
                return float(bw_match.group(1)) if bw_match else None

            # Copy
            if 'Copy:' in line:
                threads[current_threads]['Copy'] = parse_bw('Copy', line)

            # Scale
            elif 'Scale:' in line:
                threads[current_threads]['Scale'] = parse_bw('Scale', line)

            # Add
            elif 'Add:' in line:
                threads[current_threads]['Add'] = parse_bw('Add', line)

            # Triad
            elif 'Triad:' in line:
                threads[current_threads]['Triad'] = parse_bw('Triad', line)

# Create DataFrame and group by thread count to get the mean
df = pd.DataFrame([{'Threads': t, **ops} for t, ops in threads.items() if ops])
df_avg = df.groupby('Threads').mean()

# Convert MB/s to GB/s (1 GB = 1024 MB)
df_gbs = df_avg / 1024

# Rename columns to reflect the new units
df_gbs.columns = [f'{col} (GB/s)' for col in df_gbs.columns]

# Save the GB/s table to a new CSV file
df_gbs.to_csv('stream_table.csv')

# Print the GB/s table, rounded to 2 decimal places
print("\n--- STREAM Benchmark Results (GB/s) ---\n")
print(df_gbs.round(2))
