import sys
from app.ingest import read_code
from app.embedding_dedup import extract_functions, deduplicate_embeddings
from app.static_review import run_pylint
from app.compressor import compress_code


def review_file(file_path: str):
    """CLI code review entry."""

    code = read_code(file_path)

    # semantic analysis
    functions_data = extract_functions(code)
    unique_funcs, duplicates = deduplicate_embeddings(functions_data)

    # static analysis
    pylint_result = run_pylint(file_path)

    print("\n=== CLI CODE REVIEW ===\n")
    print(f"Functions detected: {len(functions_data)}")
    print(f"Duplicates found: {len(duplicates)}")

    if duplicates:
        print("\nDuplicate pairs:")
        for d in duplicates:
            print(f" - {d['func1']} ≈ {d['func2']} ({d['similarity']})")

    print("\nPylint summary:")
    print(pylint_result["output"])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py <python_file>")
        sys.exit(1)

    review_file(sys.argv[1])