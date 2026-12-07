import os
import csv
import statistics
from time import time
import durr_hoyer as durr_hoyer
from unique_val import unique_list
from durr_hoyer import Durr_hoyer1
#---------------------------------------

runs = 2 # Number of times to run the Durr-Hoyer algorithm
filename = "execution_times.csv"

# Optional: Clear or keep previous file? 
# If you want a fresh file each time, you can delete it or leave it to accumulate.

for run_num in range(1, runs + 1):
    for i in [10, 20, 30, 50]:  
        data = unique_list[:i]  
        scale = 100
        scaled_data = [round(value * scale) for value in data]
                
        # Moved inside the inner loop so it runs for every size
        start_time = time()
        best_idx, best_val = durr_hoyer.Durr_hoyer1(scaled_data)
        val = best_val / scale
        idx = best_idx
        end_time = time()
        
        exec_time = end_time - start_time
        
        # Append the result for this specific size to the CSV
        file_exists = os.path.isfile(filename)
        with open(filename, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["Run", "Size", "Execution Time (s)", "Minimum Index", "Minimum Value"])
            writer.writerow([run_num, i, exec_time, idx, val])

# Read ALL accumulated runs from the CSV after the loop finishes
all_times = []
all_values = []

with open(filename, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        all_times.append(float(row["Execution Time (s)"]))
        all_values.append(float(row["Minimum Value"]))

# Calculate statistics across all stored records
total_records = len(all_times)
average_time = statistics.mean(all_times)
stdev_time = statistics.pstdev(all_times) 
min_time = min(all_times)
max_time = max(all_times)

mean_val = statistics.mean(all_values)
stdev_val = statistics.pstdev(all_values)
min_min_val = min(all_values)
max_min_val = max(all_values)

print(f"Total accumulated records in CSV: {total_records}")
print("-" * 40)
print(f"Average execution time: {average_time/60:.4f} minutes")
print(f"Time standard deviation: {stdev_time/60:.4f} minutes")
print(f"Minimum execution time: {min_time/60:.4f} minutes")
print(f"Maximum execution time: {max_time/60:.4f} minutes")
print("-" * 40)
print(f"Mean minimum value: {mean_val:.4f}")
print(f"Value standard deviation: {stdev_val:.4f}")
print(f"Lowest minimum value: {min_min_val:.4f}")
print(f"Highest minimum value: {max_min_val:.4f}")