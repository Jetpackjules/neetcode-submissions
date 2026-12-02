class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        start, end = 0, n-1
        j = 0
        while start < end and j < 100:
            j+=1
            mid = start+int((end-start)/2)
            
            if nums[start] <= target <= nums[mid] or (nums[start] > nums[mid] and (nums[start] <= target or target <= nums[mid])):
                end = mid
            
            else:
                start = mid+1

        if nums[start] != target:
            return -1
        
        return start