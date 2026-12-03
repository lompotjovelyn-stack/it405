def my_and(a, b):
    if a == False:
        return False
    return b == True


def my_or(a, b):
    if a == True:
        return True
    return b == True


def my_not(a):
    return a == False


def my_implies(a, b):
    if a == True:
        if b == False:
            return False
    return True


def evaluate(expr):
    if type(expr) == bool:
        return expr == True

    op = expr[0]

    if op == "not":
        val = evaluate(expr[1])
        return my_not(val)

    left = evaluate(expr[1])
    right = evaluate(expr[2])

    if op == "and":
        return my_and(left, right)
    if op == "or":
        return my_or(left, right)
    if op == "implies":
        return my_implies(left, right)

    raise ValueError(f"Unknown operator: {op}")