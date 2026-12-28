class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result=[]  
        for lock in range(len(nums)):
            if nums[lock]>0:
                break
            if lock>0 and nums[lock-1]==nums[lock]:
                continue
            left=lock+1
            right=len(nums)-1
            if lock<left<right:
                while left<right:
                    curr=nums[lock]+nums[left]+nums[right]
                    if curr==0:
                        result.append([nums[lock],nums[left],nums[right]])
                        left+=1
                        right-=1
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
                    elif curr<0:
                        left+=1
                    else:
                        right-=1
        return result