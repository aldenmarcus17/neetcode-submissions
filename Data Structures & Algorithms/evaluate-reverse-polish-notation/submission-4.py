class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        OPERATORS = {"+", "-", "*", "/"}
        stack = []
        idx = 0

        while idx < len(tokens):
            if tokens[idx] in OPERATORS:
                expr1 = int(stack.pop())
                expr2 = int(stack.pop())
                result = None

                match tokens[idx]:
                    case "+": result = expr1 + expr2
                    case "-": result = expr2 - expr1
                    case "*": result = expr1 * expr2
                    case "/": result = int(expr2 / expr1)
                
                stack.append(result)
                
            else:
                stack.append(tokens[idx])
            
            idx += 1
    
        return int(stack.pop())
        