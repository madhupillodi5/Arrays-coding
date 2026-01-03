def moveZeroes(nums):
    pos = 0
    for num in nums:
        if num != 0:
            nums[pos] = num
            pos += 1
    while pos < len(nums):
        nums[pos] = 0
        pos += 1
nums = [0, 1, 4, 0, 5, 2]
moveZeroes(nums)
print(nums)
