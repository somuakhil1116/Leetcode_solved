class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        Ans=0

        for Ch in range(1,len(nums)-1):
            Left=nums[Ch-1]
            Current=nums[Ch]
            Right=nums[Ch+1]

            if Current>Left and Current>Right:
                Ans=Ans+Current
            elif Current<Left and Current<Right:
                Ans=Ans-Current

        return Ans