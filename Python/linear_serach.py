arr = [123, 456, 789, 234, 567, 891, 345, 678, 912, 147, 258, 369, 481, 592, 613]
print(arr)
key=int(input("Enter a no. to serach : "))
flag=0
for i in range(len(arr)):
    if arr[i]==key:
        flag=1
        break
if flag:
    print(f"Found at {i} index")
else:
    print("Not Found")