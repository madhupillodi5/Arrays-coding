def rotateLeft(nums):
    first = nums[0]        

    for i in range(len(nums) - 1):
        nums[i] = nums[i + 1]   

    nums[-1] = first         
nums = [1, 2, 3, 4, 5]
rotateLeft(nums)
print(nums)
