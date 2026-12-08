import numpy as np
import ast
import operator

# Constant
maxExpressionLength = 300
maxExponentLength = 100

FUNCTIONS = {
    name: getattr(np, name)
    for name in (
        "sin", "cos", "tan",
        "arcsin", "arccos", "arctan",
        "sqrt", "log", "log10",
        "exp", "abs", "floor", "ceil"
    )
}

CONSTANTS = {
    "pi": np.pi,
    "e": np.e,
}

BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}

UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

# Function to evaluate corresponding y-value(s)
def evaluateAtX(xValue, expression):
    if len(expression) > maxExpressionLength:
        raise ValueError("Expression too long")
    
    tree = ast.parse(expression, mode="eval")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Invalid constant")
            return node.value

        if isinstance(node, ast.Name):
            if node.id == "x":
                return xValue
            if node.id in CONSTANTS:
                return CONSTANTS[node.id]

            raise ValueError("Unknown name")

        if isinstance(node, ast.BinOp):
            op = BIN_OPS.get(type(node.op))
            if op is None:
                raise ValueError("Operator not allowed")

            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow):
                if np.any(np.abs(right) > maxExponentLength):
                    raise ValueError("Exponent too large")

            return op(left, right)

        if isinstance(node, ast.UnaryOp):
            op = UNARY_OPS.get(type(node.op))
            if op is None:
                raise ValueError("Unary operator not allowed")
            return op(evaluate(node.operand))

        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                raise ValueError("Invalid function")

            func = FUNCTIONS.get(node.func.id)
            if not callable(func):
                raise ValueError("Function not allowed")

            if node.keywords:
                raise ValueError("Keyword arguments not allowed")
         
            if len(node.args) != 1:
                raise ValueError("Expected one argument")

            return func(evaluate(node.args[0]))
      
        raise ValueError("Expression not allowed")

    return evaluate(tree)

def getDerivative(x, expression):
    def fun(x):
        return evaluateAtX(x, expression)
    
    h = 1e-5
    return (fun(x+h)-fun(x-h))/(2*h)