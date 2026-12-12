from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        '''
        loop thru strs, set dict key to be a tuple of sorter(word), the key is 
        a list of all the words contianing those letters.
        At the end return the dict.values in a list
        '''
        anagram = defaultdict(list)
        for i in strs:
            if tuple(sorted(i)) in anagram.keys():
                anagram[tuple(sorted(i))].append(i)
            else:
                anagram[tuple(sorted(i))].append(i)
        return list(anagram.values())
