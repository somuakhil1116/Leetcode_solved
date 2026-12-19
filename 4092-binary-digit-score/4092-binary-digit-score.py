class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        S1=bin(a).count("1")
        S2=bin(b).count("1")

        if S1<S2:
            Ans=S2//S1
        else:
            Ans=S1*S2

        return Ans