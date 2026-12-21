a = [[' ']*21 for i in range(16)]

def flood(x,y):
    if x<0 or x>=21 or y<0 or y>=16 or a[y][x]!=' ':
        return
    a[y][x] = 'R'
    flood(x+1,y)
    flood(x-1,y)
    flood(x,y+1)
    flood(x,y-1)

flood(5,5)

for row in a:
    print(''.join(row))