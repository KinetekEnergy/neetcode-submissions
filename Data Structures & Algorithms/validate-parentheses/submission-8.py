class Solution:
    def isValid(self, s: str) -> bool:

        if s[0] == ")" or s[0] == "}" or s[0] == "]":
            return False

        if len(s) < 2:
            return False

        stack = []

        for char in s:
            if char == "(" or char == "{" or char == "[":
                stack.append(char)

            if char == ")" or char == "}" or char == "]":
                try:
                    val = stack.pop()
                except IndexError:
                    return False               

                if val == "(" and char != ")":
                    return False

                if val == "{" and char != "}":
                    return False

                if val == "[" and char != "]":
                    return False

        if stack:
            return False
        
        return True