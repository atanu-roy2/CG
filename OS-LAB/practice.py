#FCFS
# n=int(input("enter the number of processes : "))
# bt=[] #burst time array

# for i in range(n):
#     bt.append(int(input("Enter the Burst time for P[",i+1,"] :")))

# WT=0
# Total_TAT=0
# Total_WT=0

# print("Processes\tBT\tWT\tTAT")

# for i in range(n):
#     TAT=WT+bt[i]
#     print(f"p{i+1}\t{bt[i]}\t{WT}\t{TAT}")
#     Total_TAT += TAT
#     Total_WT += WT
#     WT = TAT

# print("Average waiting time is : ", Total_WT/n)
# print("Average Turn Around Time is : ", Total_TAT/n)

#SJF
# n=int(input("enter the number of processes : "))
# p=[]
# for i in range(n):
#     bt=int(input("Enter the Burst time for P[",i+1,"] :"))
#     p.append((bt,i+1))

# p.sort()

# WT=0

# for bt, num in p:
#     TAT = WT + bt


#priority-non preemptive
n=int(input("enter number of processes : "))
p=[]
for i in range(n):
    bt=int(input(f"Enter the Burst time for p{i+1} :"))
    pr=int(input(f"Enter the priority for P{i+1} :"))

    p.append((pr, i+1, bt))

p.sort()

WT=0
print("Processes\tpr\tBT\tWT\tTAT")
for pr, num, bt in p:
    TAT=WT+bt
    print(f"p{num}\t\t{pr}\t{bt}\t{WT}\t{TAT}")
    WT=TAT