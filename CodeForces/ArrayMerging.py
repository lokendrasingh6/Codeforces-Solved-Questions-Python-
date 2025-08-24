#Jai Shree Ram!

#Question Link https://codeforces.com/contest/1831/problem/B
t = int(input())
while(t>0):
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
    dia ={}
    preva = a[0]
    cntra = 0
    for i in range(n):
        if(preva == a[i]):
            cntra += 1
        else:
            if(preva in dia):
                dia[preva] = max(dia[preva],cntra)
            else:
                dia[preva] = cntra
            cntra = 1
            preva = a[i]
    
    if(preva in dia):
        dia[preva] = max(dia[preva],cntra)
    else:
        dia[preva] = cntra

    dib ={}
    prevb = b[0]
    cntrb = 0
    for i in range(n):
        if(prevb == b[i]):
            cntrb += 1
        else:
            if(prevb in dib):
                dib[prevb] = max(dib[prevb],cntrb)
            else:
                dib[prevb] = cntrb
            cntrb = 1
            prevb = b[i]
    
    if(prevb in dib):
        dib[prevb] = max(dib[prevb],cntrb)
    else:
        dib[prevb] = cntrb    
    combinedSet = set(a + b)
    maxi = 0
    for i in combinedSet:
        if(i not in dia):
            dia[i] = 0
        if(i not in dib):
            dib[i] = 0
        maxi = max(maxi,dia[i]+dib[i])
    print(maxi)
    t-=1
