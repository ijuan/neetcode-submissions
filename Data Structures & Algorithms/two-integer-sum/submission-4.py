class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Find the sum given 2 nums, hash with keys = num and its
        # value = the remainder to get the sum. Then match each num
        # to see if it's in dict values, return the num and key
        # {4: 3}

        remain = {}
        for index, i in enumerate(nums):
            if i in remain.keys():
                return [remain[i], index]
            else:
                remain[target - i] = index
