class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {} #dictionary, sorted list of letters --> actual string
        for string in strs:
            chars = []
            for char in string:
                chars.append(char)
            chars = "".join(sorted(chars))
            if chars in groups: #is it in the keys?
                groups[chars].append(string)
            else:
                groups[chars] = [string]
        ans = []
        for group in groups.values(): #lists
            ans.append(group)
        return ans