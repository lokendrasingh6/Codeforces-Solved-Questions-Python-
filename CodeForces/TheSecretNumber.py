#Jai Shri Ram!

#Question Link https://codeforces.com/contest/2132/problem/B
t = int(input())
while t>0:
    n = int(input())
    r = 1
    li = []
    while(n//(1+pow(10,r))!=0):
        if n%(1+pow(10,r)) == 0:
            li.append(n//(1+pow(10,r)))
        r += 1
    if(len(li) == 0):
        print(0,end = " ")
    else:
        print(len(li))
        li.sort()
        for i in li:
            print(i,end = " ")
    print()
    t -= 1