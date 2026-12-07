import pandas as pd
df = pd.read_csv('circuit_info/100_execution_times.csv')
#df = df.drop_duplicates(subset=['Minimum Value'], keep='first')
mean_time = df['Execution Time (s)'].mean()/60
stdev_time = df['Execution Time (s)'].std()/60
mean_val = df['Minimum Value'].mean()
stdev_val = df['Minimum Value'].std()
print(f"Mean Execution Time: {mean_time:.4f} minutes")
print(f"Standard Deviation of Execution Time: {stdev_time:.4f} minutes")
print(f"Mean Minimum Value: {mean_val:.4f}")
print(f"Standard Deviation of Minimum Value: {stdev_val:.4f}")