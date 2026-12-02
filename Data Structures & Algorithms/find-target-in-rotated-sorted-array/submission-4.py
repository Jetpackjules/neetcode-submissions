class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # for i in range(len(nums)):
        #     print(nums[i])
        n = len(nums)
        start, end = 0, n-1
        # mid = int(n/2)
        j = 0
        while start < end and j < 100:
            j+=1
            mid = start+int((end-start)/2)
            # print(start, mid, end)
            # if :
                # print("ITS IN FIRST HALF")
                # ROTATION POINT!
                # MENING: all unms bigger than start andsmaller than nums present! 

            
            # targ would be in first half
            if nums[start] <= target <= nums[mid] or (nums[start] > nums[mid] and (nums[start] <= target or target <= nums[mid])):
                print(nums[start] <= target, target <= nums[mid])
                end = mid
            
            else:# nums[mid] < target <= nums[end]:
                start = mid+1
            
            # else:
            #     return -1
                
        # print(start, mid, end)
        if nums[start] != target:
            return -1
        
        return start