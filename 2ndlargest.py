def secondLargest(nums):
    nums = list(set(nums))  
    
    if len(nums) < 2:
        return -1
    
    nums.sort()             
    return nums[-2]         
print(secondLargest([8, 8, 7, 6, 5]))   
print(secondLargest([10, 10, 10, 10]))  
