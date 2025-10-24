import re
import sys

# C keywords list
keywords = {
    "int", "float", "if", "else", "while", "for", "return", "void", "char",
    "double", "switch", "case", "default", "break", "continue", "struct",
    "union", "enum", "typedef", "const", "sizeof", "long", "short", "signed",
    "unsigned", "static", "extern", "register", "volatile"
}

# Token type enumeration
class TokenType:
    KEYWORD = "Keyword"
    IDENTIFIER = "Identifier"
    OPERATOR = "Operator"
    NUMERIC_CONSTANT = "Numeric_Constant"
    CHARACTER_CONSTANT = "Character_Constant"
    STRING_LITERAL = "String_Literal"
    SPECIAL_CHARACTER = "Special_Character"
    COMMENT = "Comment"
    WHITESPACE = "Whitespace"
    NEWLINE = "Newline"

# Token class to store type and value
class Token:
    def __init__(self, token_type, value):
        self.type = token_type
        self.value = value

    def __str__(self):
        return f"{self.type}: {self.value}"

# Scanner function
def scanner(code):
    tokens = []

    # Regular expressions for C tokens (ordered carefully)
    token_specification = [
        # Comments first to avoid confusion with operators inside them
        (TokenType.COMMENT, r'//.*?$|/\*.*?\*/'),
        # String literals (e.g., "Hello World")
        (TokenType.STRING_LITERAL, r'"(\\.|[^"\\])*"'),
        # Character constants (e.g., 'a', '\n')
        (TokenType.CHARACTER_CONSTANT, r"\'(\\.|[^\\'])\'"),
        # Keywords
        (TokenType.KEYWORD, r'\b(?:' + '|'.join(keywords) + r')\b'),
        # Identifiers
        (TokenType.IDENTIFIER, r'[a-zA-Z_]\w*'),
        # Numeric constants
        (TokenType.NUMERIC_CONSTANT, r'\b\d+(\.\d+)?([eE][+-]?\d+)?\b'),
        # Operators
        (TokenType.OPERATOR, r'[+\-*/%=&|!<>]+'),
        # Special characters (punctuation)
        (TokenType.SPECIAL_CHARACTER, r'[.,;()\[\]{}]'),
        # Whitespace and newlines
        (TokenType.WHITESPACE, r'[ \t]+'),
        (TokenType.NEWLINE, r'\n')
    ]

    # Combine into one regex
    token_regex = '|'.join(f'(?P<{pair[0]}>{pair[1]})' for pair in token_specification)
    comment_flags = re.DOTALL | re.MULTILINE

    # Tokenizing code
    for match in re.finditer(token_regex, code, flags=comment_flags):
        token_type = match.lastgroup
        value = match.group(token_type)
        tokens.append(Token(token_type, value))

    return tokens

# Main
print("Enter a C code then press Ctrl+D (Linux/mac) or Ctrl+Z (Windows): ")
code = sys.stdin.read()
tokens = scanner(code)

print("\n========================================= SCANNER =============================================")
for token in tokens:
    print(token)
