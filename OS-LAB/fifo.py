pages = list(map(int, input("Enter reference string (with spaces): ").split()))
f = int(input("Enter number of frames: "))

frames = [-1] * f    # -1 means empty
k = 0                # position of oldest page
faults = 0

print("Page\tFrames\t\tStatus")
for page in pages:
    if page in frames:
        status = "Hit"
    else:
        frames[k] = page      # replace oldest
        k = (k + 1) % f
        faults += 1
        status = "Fault"
    print(page, frames, status, sep="\t")

print("Total Page Faults =", faults)
print("Total Page Hits =", len(pages) - faults)