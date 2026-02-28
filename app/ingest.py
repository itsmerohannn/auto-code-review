'''Code Ingestion Module'''
def read_code(file_path: str) -> str:
    '''Read source code from a file.'''
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()
