n = int(input("Enter number of processes: "))
bt = []
for i in range(n):
    bt.append(int(input(f"Burst time of P{i+1}: ")))

wt = 0
total_wt = 0
total_tat = 0

print("Process\tBT\tWT\tTAT")
for i in range(n):
    tat = wt + bt[i]
    print(f"P{i+1}\t{bt[i]}\t{wt}\t{tat}")
    total_wt += wt
    total_tat += tat
    wt = tat    # next process waits until this one ends

print("Average WT =", total_wt / n)
print("Average TAT =", total_tat / n)