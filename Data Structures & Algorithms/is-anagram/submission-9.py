class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # sCount = {}
        # tCount = {}

        # if len(s) != len(t):
        #     return False

        # for char in s:
        #     sCount[char] = sCount.get(char, 0) + 1

        # for char in t:
        #     tCount[char] = tCount.get(char, 0) + 1

        # if sCount == tCount:
        #     return True
        # else:
        #     return False

        # if len(s) != len(t):
        #     return False

        # countS, countT = {}, {}

        # for i in range(len(s)):
        #     countS[s[i]] = 1 + countS.get(s[i], 0)
        #     countT[t[i]] = 1 + countT.get(t[i], 0)

        # for c in countS:
        #     if countS[c] != countT.get(c, 0):
        #         return False

        # return True

        return Counter(s) == Counter(t)
