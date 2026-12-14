k=int(input("Enter whole number: "))
if k<1 or k>10:
    print("Invalid number!")
else:
    chetniC=0
    sum=0
    for i in range(11):
        if i!=0:
            proiz=k*i
            print(f"{k} x {i} = {proiz}")
            if proiz%2==0:
                chetniC+=1
            sum+=proiz
    print(f"Chetni rezultati: {chetniC}")
    print(f"Suma: {sum}")