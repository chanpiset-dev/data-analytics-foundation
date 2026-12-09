r"""Small safe evaluator for the arithmetic used by the Figure 5.4 formula.

It accepts equivalent TeX spellings (for example, slash notation and
\frac/\dfrac/\tfrac) and compares their numeric values over several t values.
"""
import ast
import math
import re


def _group(text, index):
    while index < len(text) and text[index].isspace():
        index += 1
    if index >= len(text) or text[index] != "{":
        raise ValueError("expected a braced TeX group")
    body, index = _sequence(text, index + 1, stop_at_brace=True)
    return body, index


def _sequence(text, index=0, stop_at_brace=False):
    parts = []
    while index < len(text):
        char = text[index]
        if char == "}":
            if not stop_at_brace:
                raise ValueError("unmatched closing brace")
            return "".join(parts), index + 1
        if char == "{":
            nested, index = _group(text, index)
            parts.append(f"({nested})")
            continue
        if char.isspace():
            index += 1
            continue
        if char == "\\":
            index += 1
            match = re.match(r"[A-Za-z]+|.", text[index:])
            if not match:
                raise ValueError("incomplete TeX command")
            command = match.group(0)
            index += len(command)
            if command in {"left", "right", "displaystyle", "textstyle", "scriptstyle"}:
                continue
            if command in {"frac", "dfrac", "tfrac"}:
                numerator, index = _group(text, index)
                denominator, index = _group(text, index)
                parts.append(f"(({numerator})/({denominator}))")
                continue
            if command == "sqrt":
                radicand, index = _group(text, index)
                parts.append(f"sqrt({radicand})")
                continue
            if command in {"cdot", "times"}:
                parts.append("*")
                continue
            if command in {",", ";", ":", "!"}:
                continue
            raise ValueError(f"unsupported TeX command: \\{command}")
        else:
            parts.append(char)
            index += 1
    if stop_at_brace:
        raise ValueError("unclosed TeX group")
    return "".join(parts), index


def latex_numeric_value(source, t):
    """Evaluate a simple arithmetic TeX expression safely at numeric t."""
    expression = source.strip()
    for left, right in ((r"\(", r"\)"), ("$", "$")):
        if expression.startswith(left) and expression.endswith(right):
            expression = expression[len(left):-len(right)]
    if "=" in expression:
        expression = expression.rsplit("=", 1)[1]
    expression, _ = _sequence(expression)
    expression = expression.replace("^", "**")
    # Prevent sqrt() from being mistaken for implicit multiplication.
    expression = expression.replace("sqrt(", "SQRT_OPEN(")
    expression = expression.replace("sqrt(", "SQRT_OPEN(")
    # TeX commonly omits multiplication signs, e.g. 2t and 3(t + 1).
    expression = re.sub(r"(?<=[0-9)])(?=[t(])", "*", expression)
    expression = re.sub(r"(?<=t)(?=[0-9(])", "*", expression)
    expression = re.sub(r"(?<=\))(?=[0-9t(])", "*", expression)
    expression = expression.replace("SQRT_OPEN(", "sqrt(")

    expression = expression.replace("SQRT_OPEN(", "sqrt(")
    tree = ast.parse(expression, mode="eval")
    allowed_nodes = (
        ast.Expression, ast.BinOp, ast.UnaryOp, ast.Add, ast.Sub, ast.Mult,
        ast.Div, ast.Pow, ast.UAdd, ast.USub, ast.Constant, ast.Name,
        ast.Call, ast.Load,
    )
    for node in ast.walk(tree):
        if not isinstance(node, allowed_nodes):
            raise ValueError(f"unsupported arithmetic node: {type(node).__name__}")
        if isinstance(node, ast.Name) and node.id not in {"t", "sqrt"}:
            raise ValueError(f"unsupported symbol: {node.id}")
        if isinstance(node, ast.Call) and (
            not isinstance(node.func, ast.Name) or node.func.id != "sqrt" or len(node.args) != 1 or node.keywords
        ):
            raise ValueError("only sqrt with one positional argument is allowed")
    value = eval(compile(tree, "<formula>", "eval"), {"__builtins__": {}}, {"t": float(t), "sqrt": math.sqrt})
    return float(value)


def matches_rmse_formula(source):
    """Return whether a TeX spelling is numerically equivalent to the RMSE curve."""
    try:
        for t in (0.0, 0.25, 1.5, 2.75, 3.0):
            observed = latex_numeric_value(source, t)
            expected = math.sqrt((2 * t**2 + (9 - 2 * t)**2) / 3)
            if not math.isclose(observed, expected, rel_tol=1e-11, abs_tol=1e-11):
                return False
        return True
    except (ArithmeticError, SyntaxError, TypeError, ValueError):
        return False
