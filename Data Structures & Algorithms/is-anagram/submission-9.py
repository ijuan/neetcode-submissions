class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        check = {}
        check_second = {}
        for i in s:
            if i in check.keys():
                check[i] += 1
            else:
                check[i] = 1

        for j in t:
            if j in check_second.keys():
                check_second[j] += 1
            else:
                check_second[j] = 1

        if check == check_second:
            return True
        else:
            return False