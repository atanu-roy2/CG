n = int(input("Enter number of processes: "))
p = []
for i in range(n):
    bt = int(input(f"Burst time of P{i+1}: "))
    p.append((bt, i+1))
 
p.sort()    # shortest burst time first

wt = 0

print("Process\tBT\tWT\tTAT")
for bt, num in p:
    tat = wt + bt
    print(f"P{num}\t{bt}\t{wt}\t{tat}")
    wt = tat