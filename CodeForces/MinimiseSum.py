t = int(input())
while t>0:
    n = int(input())
    a = list(map(int,input().split()))
    print(min(2*a[0],a[0]+a[1]))
    t-=1