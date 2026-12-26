class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {} #sorted --> list of strings
        for s in strs:
            sort = "".join(sorted(s))
            if sort in groups:
                groups[sort].append(s)
            else:
                groups[sort] = [s]
        ans = []
        for group in groups.values():
            ans.append(group)
        return ans