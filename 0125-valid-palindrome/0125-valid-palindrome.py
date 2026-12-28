class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned=[charecter.lower() for charecter in s if charecter.isalnum()]
        if cleaned==cleaned[::-1]:
            return True
        else:
            return False