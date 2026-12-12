nums=[10,20,30,40,50,60,70]
print(nums)
target=int(input("Enter no. to search : "))
n=len(nums)
low=0
high=n-1
while low<=high:
  mid=(low+high)//2
  if nums[mid]==target:
    print("Element found at index : ",mid)
    break
  elif nums[mid]<target:
    low=mid+1
  elif nums[mid]>target:
    high=mid-1
else:
  print("Not Found")
    