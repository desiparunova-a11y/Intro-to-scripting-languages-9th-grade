num=int(input("Enter number: "))
average=0
count=0
otlichni=0
sum=0
if num==0:
    print("There are no ocenki. sry")
while num!=0:
    if num<2 or num>6:
        print("Invalid number.")
    else:
        count+=1
        sum+=num
    if num==6:
        otlichni+=1
    num=int(input("Enter number: "))
average=sum/count
print(f"Sreden uspeh: {average:.2}")
print(f"Otlichni: {otlichni}")