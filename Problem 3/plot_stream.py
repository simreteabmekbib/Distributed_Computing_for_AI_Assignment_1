import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the correct file: stream_table_gbs.csv
df = pd.read_csv('stream_table.csv', index_col=0)

# Updated list of column names with GB/s units
kernels = ['Copy (GB/s)','Scale (GB/s)','Add (GB/s)','Triad (GB/s)']

fig, ax = plt.subplots(1,2, figsize=(12,5))

# Bandwidth plot
for kern in kernels:
    # Use the corrected column names
    ax[0].plot(df.index, df[kern], 'o-', label=kern, linewidth=2, markersize=8)

# Log scale for better visualization of differences
ax[0].set_yscale('log')
ax[0].set_xlabel('OpenMP Threads')
ax[0].set_ylabel('Memory Bandwidth (GB/s)')
ax[0].set_title('STREAM Bandwidth vs Threads (Log Scale)')
ax[0].legend()
ax[0].grid(True, alpha=0.3)
ax[0].set_xticks(df.index) # Ensure integer ticks

# Speedup plot
# Use the corrected column names
for kern in kernels:
    # Calculate speedup relative to the 1-thread result
    speedup = df[kern] / df.loc[1,kern]
    ax[1].plot(df.index, speedup, 'o-', label=kern.replace(' (GB/s)', ''), linewidth=2)

# Ideal speedup line
ax[1].plot(df.index, df.index, 'k--', alpha=0.5, label='Ideal')
ax[1].set_xlabel('OpenMP Threads')
ax[1].set_ylabel('Speedup')
ax[1].set_title('STREAM Speedup')
ax[1].legend()
ax[1].grid(True, alpha=0.3)
ax[1].set_xticks(df.index) # Ensure integer ticks

plt.tight_layout()
plt.savefig('stream_results.png', dpi=300, bbox_inches='tight')
plt.show()
