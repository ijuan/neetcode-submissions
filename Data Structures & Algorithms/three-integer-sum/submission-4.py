class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
        iterate thru nums, have a two pointer for each value on
        top of the loop
        if the index is the same as the loop index, skip that one
        put all values into a list and append that to the final list
        if we are greater than decrement the right, if we are less than, 
        increment the left
        [-1,0,1,2,-1,-4]
        [-4, -1, -1, 0, 1, 2]

        '''
        result = []
        nums_sort = sorted(nums)
        for index, i in enumerate(nums_sort):
            left = index + 1
            right = len(nums_sort) - 1
            if index > 0 and i == nums_sort[index - 1]:
                continue
            
            while left < right:

                sum_3 = i + nums_sort[left] + nums_sort[right]

                if sum_3 > 0:
                    right -= 1

                elif sum_3 < 0:
                    left += 1
                
                elif sum_3 == 0:
                    result.append([i, nums_sort[left], nums_sort[right]])
                    left += 1
                    right -= 1
                    while left < right and nums_sort[left] == nums_sort[left - 1]:
                        left += 1

        
        return result
