def removeDuplicates(nums):
    if len(nums) == 0:
        return 0

    k = 1   

    for i in range(1, len(nums)):
        if nums[i] != nums[i - 1]:
            nums[k] = nums[i]
            k += 1

    return k
nums = [0, 0, 3, 3, 5, 6]
k = removeDuplicates(nums)
print(k)
print(nums[:k])
