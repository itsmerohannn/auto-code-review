'''Code Compression Module'''
import re

def remove_comments(code: str) -> str:
    '''Remove comments from the source code.'''
    # Remove single-line comments
    code = re.sub(r'//.*', '', code)
    # Remove multi-line comments
    code = re.sub(r'/\*.*?\*/', '', code, flags=re.DOTALL)
    return code

def remove_whitespace(code: str) -> str:
    '''Remove unnecessary whitespace from the source code.'''
    # Replace multiple spaces with a single space
    code = re.sub(r'\s+', ' ', code)
    # Strip leading and trailing whitespace
    return code.strip()

def remove_blank_lines(code: str) -> str:
    '''Remove blank lines from the source code.'''
    return '\n'.join([line for line in code.splitlines() if line.strip() != ''])

def compress_code(code: str) -> str:
    '''Compress the source code by removing comments, unnecessary whitespace, and blank lines.'''
    code = remove_comments(code)
    code = remove_whitespace(code)
    code = remove_blank_lines(code)
    return code
