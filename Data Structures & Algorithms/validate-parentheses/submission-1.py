class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        #stack.append(1) push
        #stack[-1] peek
        #stack.pop() pop

        for c in s:
            if c == "(":
                stack.append(")")
            elif c == "[":
                stack.append("]")
            elif c == "{":
                stack.append("}")
            else:
                # c is not a closing bracket
                if not stack or stack.pop() !=c:
                    return False
                #if the stack is empty or the last element is not equal
                #to c, meaning something like ] = ], this is invalid
        return not stack