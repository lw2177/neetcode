class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for string in strs:
            chars = []
            for char in string:
                chars.append(char)
            chars = "".join(sorted(chars))
            if chars in groups:
                groups[chars].append(string)
            else:
                groups[chars] = [string]
        ans = []
        for group in groups.values():
            ans.append(group)
        return ans