class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for char in s:
            # opener character --> add to stack
            if char == "(" or char == "{" or char == "[":
                stack.append(char)

            # closer
            if char == ")" or char == "}" or char == "]":
                try:
                    val = stack.pop()
                except IndexError:
                    # invalid pops means an opener has no respective closer
                    # or that there is a stray closer with no opener
                    return False               

                # in any case of mismatch, --> false (no respective closer found)
                if val == "(" and char != ")" or val == "{" and char != "}" or val == "[" and char != "]":
                    return False

        # stack needs to be empty
        if stack:
            return False
        
        return True