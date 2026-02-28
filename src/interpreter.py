from lexer import TT_KEYWORD, TT_EOF
from parser import Parser

class Interpreter:
    def __init__(self):
        self.variables = {}

    def visit(self, tokens):
        idx = 0
        while idx < len(tokens):
            token = tokens[idx]

            # Logic for Variable Assignment: ठेवा [name] = [expr]
            if token.type == TT_KEYWORD and token.value == 'ठेवा':
                var_name = tokens[idx + 1].value
                # Find where the expression ends (usually end of line or next keyword)
                expr_start = idx + 3
                expr_end = expr_start
                while expr_end < len(tokens) and tokens[expr_end].type not in (TT_KEYWORD, TT_EOF):
                    expr_end += 1
                
                # Pass only the math part to the Parser
                expr_tokens = tokens[expr_start:expr_end]
                parser = Parser(expr_tokens, self.variables)
                self.variables[var_name] = parser.parse_expr()
                
                idx = expr_end # Jump to the next part of code
                
            # Logic for Print: दाखवा [name]
            elif token.type == TT_KEYWORD and token.value == 'दाखवा':
                var_name = tokens[idx + 1].value
                print(self.variables.get(var_name, var_name))
                idx += 2
            
            else:
                idx += 1