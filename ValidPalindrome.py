class Solution:
    def isPalindrome(self, s: str) -> bool:
        ans = ""
        s = s.lower()
        for i in s:
            if 'a'<=i<='z' or '0'<=i<='9':
                ans += i
        if ans == ans[::-1]:
            return True
        return False
