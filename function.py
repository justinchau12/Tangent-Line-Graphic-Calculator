import numpy as np
import math

safe_dict = {
    'pow': np.pow,
    'sin': np.sin, 'cos': np.cos, 'tan': np.tan, 
    'log': np.log, 
    'e': math.e, 'pi': math.pi
}

def getSafeFunctions():
    return safe_dict

def getDerivative(x, expression):
    def fun(x):
        return eval(expression, {'np': np}, {'x': x} | getSafeFunctions())
    
    h = 1e-5
    return (fun(x+h)-fun(x-h))/(2*h)