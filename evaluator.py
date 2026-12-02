def evaluate_expression(expr, context):

    try:
        safe_env = {**context, 'max': max, 'mod': lambda a, b: a % b}
        result = eval(expr, {"__builtins__": {}}, safe_env)
        return str(result)
    except Exception as e:
        raise ValueError(f"Ошибка вычисления выражения '{expr}': {e}")