nums=[10,40,50,1,2,90,99]
n=len(nums)
print("Unsorted Array : ",nums)
for i in range(0,n):
    min_index=i
    for j in range(i+1,n):
        if nums[j]<nums[min_index]:
            min_index=j
    nums[i],nums[min_index]=nums[min_index],nums[i]
print("Sorted Array : ",nums)