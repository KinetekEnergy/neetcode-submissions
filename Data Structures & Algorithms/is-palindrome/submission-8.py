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
        s = s.lower()

        print(s)
        for i in range(len(s)):
            if i > len(s) / 2:
                break
            if s[i] != s[len(s) - i - 1]:
                return False

        return True
