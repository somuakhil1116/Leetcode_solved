class Solution:
    def moveZeroes(self, nums):
        c=0

        for i in range(len(nums)):
            if nums[i]!=0:
                if i!=c:
                    nums[c]=nums[i]
                    nums[i]=0

                c+=1