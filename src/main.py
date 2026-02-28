from lexer import Lexer
from interpreter import Interpreter

def run(text):
    lexer = Lexer(text)
    tokens = lexer.make_tokens()
    
    interpreter = Interpreter()
    interpreter.visit(tokens)

code = """
ठेवा अ = १०
ठेवा ब = १०

ठेवा क = अ + ब 
ठेवा ड = अ - ब
ठेवा इ = अ * ब
ठेवा उ = अ / ब

दाखवा अ
दाखवा ब
दाखवा क
दाखवा ड
दाखवा इ 
दाखवा उ 
"""

if __name__ == "__main__":
    print("--- M-Lang Prototype Output ---")
    run(code)