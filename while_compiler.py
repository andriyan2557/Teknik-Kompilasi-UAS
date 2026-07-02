import re

source_code = """
while (x < 10) {
    x = x + 1;
}

"""

print("===== SOURCE CODE =====")
print(source_code)

def lexical_analysis(source):
    pattern = r'while|[A-Za-z_]\w*|\d+|<=|>=|==|<|>|\+|=|\(|\)|\{|\}|;'

    tokens = re.findall(pattern, source)

    return tokens

def token_type(token):

    if token == "while":
        return "KEYWORD"

    elif token == "(":
        return "LPAREN"

    elif token == ")":
        return "RPAREN"

    elif token == "{":
        return "LBRACE"

    elif token == "}":
        return "RBRACE"

    elif token == ";":
        return "SEMICOLON"

    elif token == "=":
        return "ASSIGN"

    elif token == "+":
        return "PLUS"

    elif token in ["<", ">", "<=", ">=", "=="]:
        return "OPERATOR"

    elif token.isdigit():
        return "NUMBER"

    else:
        return "IDENTIFIER"


# Analisis Sintaksis (Parser)

def syntax_analysis(tokens):

    if tokens[0] != "while":
        raise SyntaxError("Program harus diawali dengan keyword while.")

    ast = {
        "type": "While",
        "condition": {
            "left": tokens[2],
            "operator": tokens[3],
            "right": tokens[4]
        },
        "body": {
            "target": tokens[7],
            "left": tokens[9],
            "operator": tokens[10],
            "right": tokens[11]
        }
    }

    return ast


# Analisis Semantik

def semantic_analysis(ast):

    condition_variable = ast["condition"]["left"]
    assignment_variable = ast["body"]["target"]

    if condition_variable != assignment_variable:
        raise Exception("Error Semantik: Variabel tidak konsisten.")

    return "Semantik Valid"


# Three Address Code (TAC)

def generate_tac(ast):


    tac = []

    tac.append("L1:")

    condition = (
        f'ifFalse {ast["condition"]["left"]} '
        f'{ast["condition"]["operator"]} '
        f'{ast["condition"]["right"]} '
        f'goto L2'
    )

    tac.append(condition)

    expression = (
        f't1 = {ast["body"]["left"]} '
        f'{ast["body"]["operator"]} '
        f'{ast["body"]["right"]}'
    )

    tac.append(expression)

    assignment = f'{ast["body"]["target"]} = t1'

    tac.append(assignment)

    tac.append("goto L1")

    tac.append("L2:")

    return tac


tokens = lexical_analysis(source_code)

print("===== HASIL ANALISIS LEKSIKAL =====")

for token in tokens:
    print(f"{token:<10} -> {token_type(token)}")

print("\n===== ANALISIS SINTAKSIS (AST) =====")

ast = syntax_analysis(tokens)

print(ast)


print("\n===== ANALISIS SEMANTIK =====")

result = semantic_analysis(ast)

print(result)



print("\n===== THREE ADDRESS CODE =====")

tac = generate_tac(ast)

for line in tac:
    print(line)
