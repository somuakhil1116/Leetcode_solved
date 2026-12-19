class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        
        return sorted(s)==sorted(t)

""" 1. Check lengths
       ↓
2. Sort both strings
       ↓
3. Compare them
       ↓
Same → True
Different → False """