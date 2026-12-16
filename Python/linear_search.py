nums=[10,40,50,1,2,90,99]
print(nums)
key=int(input("Enter a no. to search : "))
for i in range(len(nums)):
    if nums[i]==key:
        print("Found")
        break
else:
    print("Not Found")
