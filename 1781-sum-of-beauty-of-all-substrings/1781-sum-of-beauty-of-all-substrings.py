class Solution:
    def beautySum(self, s: str) -> int:
        total=0

        for i in range(len(s)):
            freq={}

            for j in range(i,len(s)):
                ch=s[j]

                freq[ch]=freq.get(ch,0)+1

                maximum=max(freq.values())
                minimum=min(freq.values())

                sum=maximum-minimum

                total=total+sum
                
        return total