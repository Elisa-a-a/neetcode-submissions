class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = {}
        for str in strs:
            unique_anagram = "".join(sorted(str))
            if unique_anagram not in map:
                map[unique_anagram] = []
            map[unique_anagram].append(str)
        return list(map.values())
