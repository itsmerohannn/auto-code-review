'''Code Parsing Module'''
import ast
import typing

def extract_functions(code: str) -> typing.List[str]:
    '''Extract function names from the given source code.'''
    tree = ast.parse(code)
    return [node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]

def line_counter(code: str) -> int:
    '''Count the number of lines of code in the given source code.'''
    return len(code.splitlines())
