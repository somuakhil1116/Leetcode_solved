class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        Total=sum(nums)
        Sompaaaaa=[]

        for Ch in nums:
            Digits=sorted(str(Ch),reverse=True)
            Rearranged=int("".join(Digits))
            Sompaaaaa.append(Rearranged-Ch)

        Sompaaaaa.sort(reverse=True)

        return Total+sum(Sompaaaaa[:k])