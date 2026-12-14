n=int(input("Enter N: "))
if n<=0:
    print("Nevaliden broi.")
else:
    posCount=0
    negCount=0
    equal=0
    for _ in range(n):
        num=int(input("Enter number: "))
        if num>0:
            posCount+=1
        if num<0:
            negCount+=1
        if num==0:
            equal+=1
    print(f"The number of positive numbers: {posCount}")
    print(f"The number of negatrive numbers: {negCount}")
    print(f"The amount of numbers equal to zero: {equal}")