class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left=0
        right=len(nums)-1
        while left<right:
            mid=(right+left)//2
            if nums[mid]==target:
                return mid
            elif nums[mid]<target:
                left=mid+1
                print('now right is ',right)
            else:
                right=mid-1
                print('now left is ',left)
        print(left,right)
        if nums[left]!=target:
            return -1
        else:
            return left
                