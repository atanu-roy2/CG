n = int(input("Enter number of processes: "))
at = []
bt = []
pr = []
for i in range(n):
    at.append(int(input(f"Arrival time of P{i+1}: ")))
    bt.append(int(input(f"Burst time of P{i+1}: ")))
    pr.append(int(input(f"Priority of P{i+1}: ")))

rt = bt.copy()    # remaining time
ct = [0] * n      # completion time
time = 0
done = 0

while done < n:
    ready = [i for i in range(n) if at[i] <= time and rt[i] > 0]
    time += 1
    if ready:
        s = min(ready, key=lambda i: pr[i])    # highest priority
        rt[s] -= 1
        if rt[s] == 0:
            ct[s] = time
            done += 1

total_wt = 0
total_tat = 0
print("PID\tAT\tBT\tPR\tCT\tTAT\tWT")
for i in range(n):
    tat = ct[i] - at[i]
    wt = tat - bt[i]
    total_tat += tat
    total_wt += wt
    print(f"P{i+1}\t{at[i]}\t{bt[i]}\t{pr[i]}\t{ct[i]}\t{tat}\t{wt}")

print("Average TAT =", total_tat / n)
print("Average WT =", total_wt / n)