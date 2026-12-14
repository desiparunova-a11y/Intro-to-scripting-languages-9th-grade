N=int(input("Enter N: "))
if N<1:
    print("Invalid number.")
else:
    sum=0
    chetni=0
    proizvedenie=1
    for i in range(N+1):
        sum+=i
        if i%2==0:
            chetni+=i
        if i!=0:
            proizvedenie*=i
    print(f"Sum of all numbers: {sum}")
    print(f"Sum of chetni chisla: {chetni}")
    print(f"Proizvedenie: {proizvedenie}")
