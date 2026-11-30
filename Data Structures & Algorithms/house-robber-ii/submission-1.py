class Solution:
    def rob(self, nums: List[int]) -> int:
        # GOAL:
        # Find house with highest value, and start there?

        # Greedy
        # subtractfirst house val fromlast house?
        # yep.
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        def simRob(numbs):
            prev = [0]*2

            for house in numbs:
                prev[1], prev[0] = max(prev[1], prev[0] + house), prev[1]
                print(prev)
            return max(prev)
        

        nums2 = nums[1:]
        nums = nums[:-1]
        print(nums)
        print(nums2)
        
        return max(simRob(nums), simRob(nums2))
        