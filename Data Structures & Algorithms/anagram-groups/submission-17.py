class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {} #sorted --> list of strings
        for string in strs:
            sort = "".join(sorted(string))
            if sort in groups:
                groups[sort].append(string)
            else:
                groups[sort] = [string]
        ans = []
        for group in groups.values():
            ans.append(group)
        return ans