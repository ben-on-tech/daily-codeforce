t = int(input())
out = []
for _ in range(t):
    n = int(input())
    a = list(map(int,input().split()))
    
    if a[0] == a[1]:
        majority = a[0]
    else:
        majority = a[0] if a[0] == a[2] else a[1]
        
    for i in range(n):
        if a[i] != majority:
            out.append(i+1)
            break
for x in range(t):
    print(out[x])
