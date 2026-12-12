from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = defaultdict(list)

        for i in strs:
            key = tuple(sorted(i))
            anagram[key].append(i)
        return list(anagram.values())