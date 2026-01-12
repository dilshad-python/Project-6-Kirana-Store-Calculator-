sum = 0
l =[]
while True:
    User = input("Enter Price or enter 'q' to Exit : \n")
    if User != 'q':
        sum =sum+int(User)
        print(f"The Price Is Now : {sum}")
    else:
        print(f"You Have exit\n Total  Price is {sum}")
        break

with open("recipt.txt",'w') as f:
    for l in User:
       f.write(l)