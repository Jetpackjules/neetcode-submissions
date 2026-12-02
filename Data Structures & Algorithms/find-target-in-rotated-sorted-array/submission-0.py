class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # for i in range(len(nums)):
        #     print(nums[i])
        
        for i, num in enumerate(nums):
            if num == target:
                return i
        return -1
