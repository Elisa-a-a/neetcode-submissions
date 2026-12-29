class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_split = sorted(list(s))
        t_split = sorted(list(t))
        if s_split == t_split:
            return True
        return False