nums = [3,5,6,8,9,10,20]

def check_sorted(nums):

 for i in range (len(nums)-1,-1,-1):
    if nums[len(nums)-1]<nums[i]:
        return False
    return True