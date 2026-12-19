class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        letter = set(sentence)

        if len(letter)==26:
            return True
        else:
            return False