class Solution:
    def reverseWords(self, s: str) -> str:
        words=s.split()
        words.reverse()
        return " ".join(words)



"""        STRING
           ↓
       split()
           ↓
         LIST
           ↓
       reverse()
           ↓
    REVERSED LIST
           ↓
        join()
           ↓
     FINAL STRING"""