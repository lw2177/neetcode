class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for string in strs:
            lst1 = []
            for i in range(len(string)):
                lst1.append(string[i])
            lst1 = "".join(sorted(lst1))
            if lst1 in groups.keys():
                groups[lst1].append(string)
            else:
                groups[lst1] = [string]
        ans = []
        for group in groups.values():
            ans.append(group)
        return ans