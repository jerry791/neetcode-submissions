from collections import deque
class Solution:
    def isValid(self, s: str) -> bool:
        stack_s=deque()
        array_s=list(s)
        for i in array_s:
            if i==')':
                if not stack_s:
                    return False
                if stack_s[-1]!='(':
                    return False
                else:
                    stack_s.pop()
            if i=='}':
                if not stack_s:
                    return False
                if stack_s[-1]!='{':
                    return False
                else:
                    stack_s.pop()
            if i==']':
                if not stack_s:
                    return False
                if stack_s[-1]!='[':
                    return False
                else:
                    stack_s.pop()
            if i=='(' or i=='{' or i=='[':
                stack_s.append(i)
        if stack_s:
            return False
        else:
            return True
            