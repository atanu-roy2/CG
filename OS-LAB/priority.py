n = int(input("Enter number of processes: "))
p = []
for i in range(n):
    bt = int(input(f"Burst time of P{i+1}: "))
    pr = int(input(f"Priority of P{i+1}: "))
    p.append((pr, i+1, bt))

p.sort()    # highest priority first

wt = 0
total_wt = 0
total_tat = 0

print("Process\tBT\tPriority\tWT\tTAT")
for pr, num, bt in p:
    tat = wt + bt
    print(f"P{num}\t{bt}\t{pr}\t\t{wt}\t{tat}")
    total_wt += wt
    total_tat += tat
    wt = tat

print("Average WT =", total_wt / n)
print("Average TAT =", total_tat / n)