pages = list(map(int, input("Enter reference string (with spaces): ").split()))
f = int(input("Enter number of frames: "))

frames = [-1] * f    # -1 means empty
faults = 0

print("Page\tFrames\t\tStatus")
for i in range(len(pages)):
    page = pages[i]
    if page in frames:
        status = "Hit"
    else:
        if -1 in frames:
            pos = frames.index(-1)    # empty frame
        else:
            past = pages[:i][::-1]    # recent pages first
            lru = max(frames, key=past.index)
            pos = frames.index(lru)
        frames[pos] = page
        faults += 1
        status = "Fault"
    print(page, frames, status, sep="\t")

print("Total Page Faults =", faults)
print("Total Page Hits =", len(pages) - faults)