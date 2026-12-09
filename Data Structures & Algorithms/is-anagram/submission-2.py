class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
     #1 Exit early if the two strings have different lengths
     if len(s) != len(t):
        return False
     #2 Count character frequencies in both strings and return whether they match
     return Counter(s) == Counter(t)