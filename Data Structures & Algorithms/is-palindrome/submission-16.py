class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(s.strip().split())
        newStr = ''
        for c in s:
            if c.isalnum():
                newStr += c.lower()
        return newStr == newStr[::-1]