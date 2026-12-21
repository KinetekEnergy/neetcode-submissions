class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.replace(" ", "")
        s = s.replace("?", "")
        s = s.replace(".", "")
        s = s.replace("!", "")
        s = s.replace(",", "")
        s = s.replace("'", "")
        s = s.replace(":", "")
        s = s.replace("]", "")
        # s.replace(" ", "")
        s = s.lower()

        print(s)
        for i in range(len(s)):
            # print(i)
            # print(len(s))
            # print(len(s) - i)
            # print(s[len(s) - i - 1])
            # print()
            if s[i] != s[len(s) - i - 1]:
                return False

        return True
