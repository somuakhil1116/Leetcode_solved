class Solution:
    def sortedSquares(self, nums):
        n=len(nums)

        res=[0]*n

        i=0
        j=n-1
        c=n-1

        while i<=j:
            if nums[i]*nums[i]>nums[j]*nums[j]:
                res[c]=nums[i]*nums[i]
                i+=1
            else:
                res[c]=nums[j]*nums[j]
                j-=1

            c-=1

        return res