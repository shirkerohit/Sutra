from lexer import *

class Parser:
    def __init__(self, tokens, variables):
        self.tokens = tokens
        self.variables = variables
        self.pos = 0
        self.current_token = self.tokens[self.pos]

    def advance(self):
        self.pos += 1
        if self.pos < len(self.tokens):
            self.current_token = self.tokens[self.pos]

    def parse_factor(self):
        token = self.current_token
        
        if token.type in (TT_INT, TT_FLOAT):
            self.advance()
            return token.value
            
        elif token.type == TT_IDENTIFIER:
            self.advance()
            return self.variables.get(token.value, 0)
            
        elif token.type == TT_LPAREN:
            self.advance()
            result = self.parse_expr()
            if self.current_token.type == TT_RPAREN:
                self.advance()
            return result
        return 0

    def parse_term(self):
        left = self.parse_factor()
        while self.current_token.type in (TT_MUL, TT_DIV):
            op = self.current_token.type
            self.advance()
            right = self.parse_factor()
            if op == TT_MUL: left *= right
            if op == TT_DIV: left /= right
        return left

    def parse_expr(self):
        left = self.parse_term()
        while self.current_token.type in (TT_PLUS, TT_MINUS):
            op = self.current_token.type
            self.advance()
            right = self.parse_term()
            if op == TT_PLUS: left += right
            if op == TT_MINUS: left -= right
        return left