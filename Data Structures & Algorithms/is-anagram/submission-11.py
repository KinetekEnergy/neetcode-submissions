class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sCount, tCount = {}, {}

        # if the strings are diff length we know its not anagram
        if len(s) != len(t):
            return False

        for char in s:
            sCount[char] = sCount.get(char, 0) + 1

        for char in t:
            tCount[char] = tCount.get(char, 0) + 1

        if sCount == tCount:
            return True
        else:
            return False