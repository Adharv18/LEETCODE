class Solution: 
    def isPalindrome(self,n : int):
        n = str(n)
        if n == n[::-1]:
            return True
        else:
            return False

vk = Solution()
vk.isPalindrome(121)
vk.isPalindrome(-121)
