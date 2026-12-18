class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        '''str = s[::-1]
        arr = list(str)
        i=0
        first= []
        while arr[i] != " ":
            
            i += 1
        return i'''
        return len(s.split()[-1])
        
