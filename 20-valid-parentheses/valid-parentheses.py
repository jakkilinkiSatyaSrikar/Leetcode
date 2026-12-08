class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)==1:
            return False
        stack = []
        opens = ['(','{','[']
        closes = [')','}',']']
        for i in s:
            if i in opens:
                stack.append(i)
            elif i in closes:
                if stack:
                    if i == ')' and stack[-1]=='(':
                        stack.pop()
                    elif i=='}' and stack[-1]=='{':
                        stack.pop()
                    elif i==']' and stack[-1]=='[':
                        stack.pop()
                    else:
                        return False
                else:
                    stack.append(i)
        return len(stack) == 0