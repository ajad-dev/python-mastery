def add(x : int, y : int) -> dict[str,str]:
    return {"operation" : "addition" , "operands" : f"{x} and {y}" , "result" : f"{x + y}"}

def subtract(x : int, y : int) -> dict[str,str]:
    return {"operation" : "subtraction" , "operands" : f"{x} and {y}" , "result" : f"{x - y}"}

def multiplier(x : int, y : int) -> dict[str,str]:
    return {"operation" : "multiplication" , "operands" : f"{x} and {y}" , "result" : f"{x * y}"}

def division(x : int, y : int) -> dict[str,str]:
    return {"operation" : "division" , "operands" : f"{x} and {y}" , "result" : f"{x / y}"}

def floor_division(x : int, y : int) -> dict[str,str]:
    return {"operation" : "floor division" , "operands" : f"{x} and {y}" , "result" : f"{x // y}"}

def modulus(x : int, y : int) -> dict[str,str]:
    return {"operation" : "modulus" , "operands" : f"{x} and {y}" , "result" : f"{x % y}"}

def exponentiation(x : int, y : int) -> dict[str,str]:
    return {"operation" : "exponentiation" , "operands" : f"{x} and {y}" , "result" : f"{x ** y}"}