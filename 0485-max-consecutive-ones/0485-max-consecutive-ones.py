class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        n = len(nums)

        count = 0
        maximum = 0

        for i in range(0,n):
            if nums[i]==1:
                count=count+1

                if count>maximum:
                    maximum=count

            else:
                count=0

        return maximum