class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 == 1:
            return False

        stack = []
        pairs = {")": "(", "}": "{", "]": "["}

        for c in s:
            if c in pairs:  # 遇到右括號
                if not stack or stack[-1] != pairs[c]:
                    return False
                stack.pop()
            else:           # 遇到左括號
                stack.append(c)

        return not stack