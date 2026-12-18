from typing import List

class Solution:
    def removeDuplicates(self, n: List[int]) -> int:
        if not n:
            return 0

        c = 1
        for i in range(1, len(n)):
            if n[i] != n[i - 1]:
                n[c] = n[i]
                c += 1

        return c