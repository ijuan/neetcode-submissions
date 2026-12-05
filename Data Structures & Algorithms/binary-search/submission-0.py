class Solution:
    def search(self, nums: List[int], target: int) -> int:
        start = 0
        finish = len(nums) - 1

        while start <= finish:
            middle = start + (finish - start) // 2
            middle_value = nums[middle]

            if middle_value == target:
                return middle
            
            elif middle_value < target:
                start = middle + 1

            elif middle_value > target:
                finish = middle - 1

        return -1

        