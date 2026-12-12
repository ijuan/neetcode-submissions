class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
        A way I could check for this is 2 pointers,
        if every letter matches otw to the middle,
        it is a palindrome, if not i return False
        '''
        string = ''
        for i in s:
            if i.isalnum():
                string += i.lower()
        
        left = 0
        right = len(string) -1

        while left <= right:
            if string[left] == string[right]:
                left += 1
                right -= 1
            else:
                return False
        return True
