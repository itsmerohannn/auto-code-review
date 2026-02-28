'''Embedding Deduplication Module'''
import ast
import typing
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def extract_functions_semantic(code: str) -> typing.List[str]:
    '''Extract function names from the given source code.'''
    tree = ast.parse(code)
    lines = code.splitlines()
    functions = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            start = node.lineno - 1
            end = node.end_lineno
            func_code = '\n'.join(lines[start:end])
            normalized = normalize_code(func_code)
            signature = get_function_signature(func_code)
            combined = signature + " " + normalized
            functions.append({"name": node.name, "code": combined})
    return functions

def embedding_dedup(functions: typing.List[str]):
    '''Deduplicate function embeddings based on cosine similarity.'''
    vectorizer = TfidfVectorizer()
    embeddings = vectorizer.fit_transform(functions)
    return  embeddings.toarray()

def deduplicate_embeddings(embeddings: typing.List[str], threshold: float = 0.85) -> typing.Tuple[typing.List[str], typing.List[typing.Tuple[int, int, float]]]:
    '''Remove duplicate embeddings based on cosine similarity and return unique embeddings along with pairs of duplicates.'''
    if len(embeddings) == 0:
        return embeddings, []
    
    codes = [func["code"] for func in embeddings]
    names = [func["name"] for func in embeddings]
    vectors = embedding_dedup(codes)
    similarity_matrix = cosine_similarity(vectors)

    to_keep = []
    to_remove = set()
    duplicate_pairs = []
    for i in range(len(embeddings)):
        is_duplicate = False
        for j in range(i):
            if similarity_matrix[i][j] > threshold:
                is_duplicate = True
                to_remove.add(i)
                duplicate_pairs.append({
                    "func1": names[j],
                    "func2": names[i],
                    "similarity": round(float(similarity_matrix[i][j]), 3)
                })
                break
        if not is_duplicate:
            to_keep.append(embeddings[i])
    print("DUPLICATES FOUND:", duplicate_pairs)
    return to_keep, duplicate_pairs

def get_function_signature(code: str) -> str:
    """
    Create structural signature of function.
    Ignores variable names and focuses on operations.
    """
    try:
        tree = ast.parse(code)
    except Exception:
        return code

    tokens = []

    for node in ast.walk(tree):
        tokens.append(type(node).__name__)

    return " ".join(tokens)

def normalize_code(code: str) -> str:
    '''Normalize code by replacing function and variable names with generic names.'''
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return code
    
    class Normalizer(ast.NodeTransformer):
        def visit_FunctionDef(self, node):
            node.name = "func"
            self.generic_visit(node)
            return node
        
        def visit_Name(self, node):
            return ast.copy_location(ast.Name(id="var", ctx=node.ctx), node)
        
    tree = Normalizer().visit(tree)
    ast.fix_missing_locations(tree)

    normalized = ast.unparse(tree)

    # remove extra whitespace for better similarity
    normalized = " ".join(normalized.split())

    return normalized
