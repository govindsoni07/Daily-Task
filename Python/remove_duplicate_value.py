def removeDuplicates(nums):
    for i in range(len(nums)-1, 0, -1):
        if nums[i] == nums[i-1]:
            nums.pop(i)
    return len(nums)

nums = [1, 1, 2, 2, 3]
k = removeDuplicates(nums)
print(k)
print(nums)