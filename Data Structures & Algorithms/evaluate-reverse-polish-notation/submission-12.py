class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        symbols = {"+", "-", "/", "*"}

        for t in tokens:
            if t not in symbols:
                stack.append(int(t))
            else:
                op1 = stack.pop()
                op2 = stack.pop()

                if t == "+":
                    stack.append(op2 + op1)
                elif t == "*":
                    stack.append(op2 * op1)
                elif t == "-":
                    stack.append(op2 - op1)
                else:
                    stack.append(int(op2 / op1))

            #print(stack)
        return stack[0]