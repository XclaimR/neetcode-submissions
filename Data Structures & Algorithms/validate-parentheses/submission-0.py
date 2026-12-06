class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracketmap = {")": "(", "]": "[", "}": "{"}

        for c in s:
            if c in bracketmap:
                if stack and stack[-1] == bracketmap[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False
        