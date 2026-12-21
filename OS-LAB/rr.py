n = int(input("Enter number of processes: "))
tq = int(input("Enter time quantum: "))
at = []
bt = []
for i in range(n):
    at.append(int(input(f"Arrival time of P{i+1}: ")))
    bt.append(int(input(f"Burst time of P{i+1}: ")))

rt = bt.copy()    # remaining time
ct = [0] * n      # completion time
time = 0
done = 0

while done < n:
    found = False
    for i in range(n):
        if at[i] <= time and rt[i] > 0:
            found = True
            run = min(tq, rt[i])
            time += run
            rt[i] -= run
            if rt[i] == 0:
                ct[i] = time
                done += 1
    if not found:
        time += 1    # CPU is idle

total_wt = 0
total_tat = 0
print("PID\tAT\tBT\tCT\tTAT\tWT")
for i in range(n):
    tat = ct[i] - at[i]
    wt = tat - bt[i]
    total_tat += tat
    total_wt += wt
    print(f"P{i+1}\t{at[i]}\t{bt[i]}\t{ct[i]}\t{tat}\t{wt}")

print("Average TAT =", total_tat / n)
print("Average WT =", total_wt / n)