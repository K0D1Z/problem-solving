class Solution:
    def interpret(self, command: str) -> str:
        stack = []
        for s in command:
            if stack and s == ")":
                if stack[-1] == "(":
                    stack.pop()
                    stack.append('o')
                if len(stack) > 2:
                    if stack[-1] == 'l' and stack[-2] == 'a' and stack[-3] == '(':
                        stack.pop()
                        stack.pop()
                        stack.pop()
                        stack.append('a')
                        stack.append('l')
            else:
                stack.append(s)
        return "".join(stack)        