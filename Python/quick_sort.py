def partaion(nums,low,high):
    pivot=nums[low]
    i=low
    j=high
    while i<j:
        while nums[i]<=pivot and i<=high-1:
            i+=1
        while nums[j]>pivot and j>=low+1:
            j-=1
        if i<j:
            nums[i],nums[j]=nums[j],nums[i]
    nums[low],nums[j]=nums[j],nums[low]
    return j

def quick_sort(nums,low,high):
    if low<high:
        p=partaion(nums,low,high)
        quick_sort(nums,low,p-1)
        quick_sort(nums,p+1,high)
nums = [5, 3, 8, 4, 2, 7, 1, 6]
quick_sort(nums,0,len(nums)-1)
print("Sorted Array : ",nums)   
