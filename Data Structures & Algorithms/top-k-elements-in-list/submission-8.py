from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        freq = [[] for i in range(len(nums) + 1)]

        for n, c in count.items():
            freq[c].append(n)
        
        result = []
        for j in range(len(freq) -1, 0, -1):
            for p in freq[j]:
                result.append(p)
                if len(result) == k:
                    return result

                    
