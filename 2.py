m1=int(input("enter marks for test 1:"))
m2=int(input("enter the marks test 2:"))
m3=int(input("enter the marks test 3:"))
averagemarks=0
if m1<m2 and m1<m3:
    averagemarks=(m2+m3)/2
elif m2<m1 and m2<m3:
    averagemarks=(m1+m3)/2 
elif m3<m1 and m3<m2:
    averagemarks=(m2+m3)/2
print("averagemarks",averagemarks)