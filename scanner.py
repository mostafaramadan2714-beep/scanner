import re
import sys

# Define token patterns
TOKEN_TYPES = {
    'KEYWORD': r'\b(?:int|float|double|char|return|if|else|for|while|namespace|template|include|define)\b',
    'IDENTIFIER': r'\b[a-zA-Z_][a-zA-Z0-9_]*\b',
    'PREPROCESSOR': r'#\s*(?:include|define)\b',
    'CONSTANT_FLOAT': r'\b\d+\.\d+\b',
    'CONSTANT_INT': r'\b\d+\b',
    'OPERATOR': r'(==|!=|<=|>=|\+\+|--|\+=|-=|\*=|/=|&&|\|\||[+\-*/=<>!&|%^~])',
    'PUNCTUATOR': r'[{}();,<>]',
    'STRING_LITERAL': r'"(?:\\.|[^"\\])*"',
    'COMMENT_SINGLE': r'//.*',
    'COMMENT_MULTI': r'/\*[\s\S]*?\*/',
}

# Lexer class
class Lexer:
    def __init__(self, code):
        self.code = code
        self.tokens = []

    def tokenize(self):
        # Remove comments
        self.code = re.sub(TOKEN_TYPES['COMMENT_MULTI'], '', self.code)
        self.code = re.sub(TOKEN_TYPES['COMMENT_SINGLE'], '', self.code)

        # Tokenization process
        while self.code:
            self.code = self.code.lstrip()
            matched = False
            for token_type, pattern in TOKEN_TYPES.items():
                regex = re.compile(pattern)
                match = regex.match(self.code)
                if match:
                    token_value = match.group(0)
                    self.tokens.append((token_type, token_value))
                    self.code = self.code[match.end():]
                    matched = True
                    break
            if not matched:
                if self.code:
                    # Ignore unknown symbols
                    self.code = self.code[1:]

        return self.tokens

# Function to read source code from file
def read_source_code(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

# Function to write tokens to output file
def write_tokens_to_file(tokens, output_file):
    with open(output_file, 'w', encoding='utf-8') as f:
        for token_type, token_value in tokens:
            f.write(f"Token Type: {token_type}, Token Value: {token_value}\n")

# ---------------------------- Main ----------------------------
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python scanner.py input_file.cpp output_file.txt")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # Read and analyze source code
    source_code = read_source_code(input_file)
    lexer = Lexer(source_code)
    tokens = lexer.tokenize()

    # Write results to file
    write_tokens_to_file(tokens, output_file)
    print(f" Tokenization completed. Results saved to '{output_file}'")
