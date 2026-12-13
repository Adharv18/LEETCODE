class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []
        top = -1
        for i in range(len(operations)):
            if operations[i] not in ["+","C","D"]:
                stack.append(int(operations[i]))
                top += 1
            elif operations[i] == "+":
                ans = stack[-1]+stack[-2]
                stack.append(ans)
                top += 1
            elif operations[i] == "C":
                stack.pop()
                top -= 1
            elif operations[i] == "D":
                stack.append(stack[-1]*2)
                top += 1
        return sum(stack)
