#Jai Shree Ram!

#Question Link https://codeforces.com/contest/2125/problem/A
t = int(input())

while t > 0:
    s = input()
    i = 0
    j = 1
    k = 2
    if 'FFT' in s:
        reverse = ''.join(sorted(s,reverse=True))
        print(reverse)
    elif 'NTT' in s:
        reverse = ''.join(sorted(s,reverse=True))
        print(reverse)
    else:
        print(s)
    t-=1
    
