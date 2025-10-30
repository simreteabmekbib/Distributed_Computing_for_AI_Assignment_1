# plot_results.py
import pandas as pd
import matplotlib.pyplot as plt
import sys
if len(sys.argv) != 2:
    print("Usage: plot_results.py <results.csv>")
    sys.exit(1)

df = pd.read_csv(sys.argv[1])
# Get serial time from file (impl==serial)
serial_time = df[(df.impl=='serial') & (df.threads==1)]['time'].values[0]

# Compute speedup and efficiency
df['speedup'] = serial_time / df['time']
df['efficiency'] = df['speedup'] / df['threads']

# separate implementations
for impl in df.impl.unique():
    if impl == 'serial':
        continue
    sub = df[df.impl == impl].sort_values('threads')
    plt.figure()
    plt.plot(sub.threads, sub.speedup, marker='o')
    plt.title(f"Speedup: {impl}")
    plt.xlabel("Threads")
    plt.ylabel("Speedup")
    plt.grid(True)
    plt.savefig(f"speedup_{impl}.png")

    plt.figure()
    plt.plot(sub.threads, sub.efficiency, marker='o')
    plt.title(f"Efficiency: {impl}")
    plt.xlabel("Threads")
    plt.ylabel("Efficiency")
    plt.ylim(0,1.1)
    plt.grid(True)
    plt.savefig(f"efficiency_{impl}.png")

print("Plots saved as speedup_<impl>.png and efficiency_<impl>.png")
# Optionally show
# plt.show()
