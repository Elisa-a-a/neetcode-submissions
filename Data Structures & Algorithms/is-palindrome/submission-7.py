class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_list = [ch for ch in s.lower() if ch.isalnum()]
        length = len(s_list)
        for i in range(length//2):
            if length==1:
                return TRUE
            end = length-i-1
            if s_list[i]!=s_list[end]:
                return False
        return True