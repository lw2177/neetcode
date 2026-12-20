class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {} #sorted --> list of words
        for word in strs:
            sort = "".join(sorted(word))
            if sort in groups:
                groups[sort].append(word)
            else:
                groups[sort] = [word]
        ans = []
        for group in groups.values():
            ans.append(group)
        return ans