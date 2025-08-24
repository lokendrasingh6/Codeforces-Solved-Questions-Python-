#JAI MATA DI!

#Question Link https://codeforces.com/contest/2127/problem/A 

t = int(input())
while t > 0:
    n = int(input())
    arr = list(map(int, input().split()))  # read n numbers in one line
    flag = False
    cnt = 0
    r = -100
    for x in arr:
        if x == 0:
            flag = True
        if x != 0 and x != -1 and r != x:
            cnt += 1
            r = x
    if flag:
        print("NO")
    elif cnt > 1:
        print("NO")
    else:
        print("YES")
    t -= 1
