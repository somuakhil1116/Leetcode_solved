class Solution:
    def countSubarrays(self, nums: list[int], minK: int, maxK: int) -> int:
        Ans=0
        Valid_Start=0

        for Ch in range(len(nums)):
            if nums[Ch]<minK or nums[Ch]>maxK:
                Valid_Start=Ch+1
            else:
                Ans=Ans+Ch-Valid_Start+1
                
        return Ans