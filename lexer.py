import re
TOKEN_TYPES = [
    ('NUMBER', r'[+-]?(?:[1-9][0-9]*|0)'),
    ('NAME', r'[A-Z]+'),
    ('ASSIGN', r'<-'),
    ('LBRACE', r'\{'),
    ('RBRACE', r'\}'),
    ('LPAREN', r'\('),
    ('RPAREN', r'\)'),
    ('PLUS', r'\+'),
    ('MINUS', r'-'),
    ('COMMA', r','),
    ('KEYWORD', r'\b(?:list|max|mod)\b'),
    ('SKIP', r'[ \t\n]+'),
    ('MISMATCH', r'.'),
]


def tokenize(text):
    text = re.sub(r'/\*.*?\*/', '', text, flags=re.DOTALL)

    tokens = []
    pos = 0
    while pos < len(text):
        match = None
        for token_type, pattern in TOKEN_TYPES:
            regex = re.compile(pattern)
            match = regex.match(text, pos)
            if match:
                value = match.group(0)
                if token_type != 'SKIP':
                    tokens.append((token_type, value))
                pos = match.end()
                break
        if not match:
            raise SyntaxError(f"Неизвестный символ: '{text[pos]}' в позиции {pos}")

    tokens.append(('EOF', ''))
    return tokens