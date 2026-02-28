import re

# Token Types
TT_INT        = 'INT'
TT_FLOAT      = 'FLOAT'
TT_IDENTIFIER = 'IDENTIFIER'
TT_KEYWORD    = 'KEYWORD'
TT_PLUS       = 'PLUS'
TT_MINUS      = 'MINUS'
TT_MUL        = 'MUL'
TT_DIV        = 'DIV'
TT_EQ         = 'EQ'
TT_LPAREN     = 'LPAREN'
TT_RPAREN     = 'RPAREN'
TT_EOF        = 'EOF'

KEYWORDS = ['ठेवा', 'दाखवा', 'जर', 'तर']

class Token:
    def __init__(self, type_, value=None):
        self.type = type_
        self.value = value
    
    def __repr__(self):
        return f'{self.type}:{self.value}' if self.value is not None else f'{self.type}'

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = -1
        self.current_char = None
        self.advance()

    def advance(self):
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def make_tokens(self):
        tokens = []
        while self.current_char is not None:
            if self.current_char in ' \t\n\r':
                self.advance()
            elif self.current_char.isdigit():
                tokens.append(self.make_number())
            elif self.is_marathi(self.current_char) or self.current_char.isalpha():
                tokens.append(self.make_identifier())
            elif self.current_char == '+':
                tokens.append(Token(TT_PLUS)); self.advance()
            elif self.current_char == '-':
                tokens.append(Token(TT_MINUS)); self.advance()
            elif self.current_char == '*':
                tokens.append(Token(TT_MUL)); self.advance()
            elif self.current_char == '/':
                tokens.append(Token(TT_DIV)); self.advance()
            elif self.current_char == '=':
                tokens.append(Token(TT_EQ)); self.advance()
            elif self.current_char == '(':
                tokens.append(Token(TT_LPAREN)); self.advance()
            elif self.current_char == ')':
                tokens.append(Token(TT_RPAREN)); self.advance()
            else:
                self.advance()
        
        tokens.append(Token(TT_EOF))
        return tokens

    def is_marathi(self, char):
        return '\u0900' <= char <= '\u097F'

    def make_number(self):
        num_str = ''
        dot_count = 0
        while self.current_char is not None and (self.current_char.isdigit() or self.current_char == '.'):
            if self.current_char == '.':
                if dot_count == 1: break
                dot_count += 1
            num_str += self.current_char
            self.advance()
        return Token(TT_FLOAT, float(num_str)) if dot_count == 1 else Token(TT_INT, int(num_str))

    def make_identifier(self):
        id_str = ''
        while self.current_char is not None and (self.current_char.isalnum() or self.is_marathi(self.current_char)):
            id_str += self.current_char
            self.advance()
        tok_type = TT_KEYWORD if id_str in KEYWORDS else TT_IDENTIFIER
        return Token(tok_type, id_str)