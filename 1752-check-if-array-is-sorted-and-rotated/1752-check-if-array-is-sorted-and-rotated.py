class Solution:
    def check(self, arr: List[int]) -> bool:
        c = 0
        l = len(arr)
        for i in range (l-1):
            if(arr[i]>arr[i+1]):
                 c+=1

        if(arr[0]<arr[l-1]):
            c+=1
        return c<=1