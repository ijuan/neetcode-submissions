class Solution:
    def isPalindrome(self, s: str) -> bool:        
        left = 0
        right = len(s) -1
        string = s.lower()
        while left <= right:
            if not string[left].isalnum():
                left += 1
                continue
            elif not string[right].isalnum():
                right -= 1
                continue

            if string[left] == string[right]:
                left += 1
                right -= 1
            else:
                return False
        return True
