import subprocess
import typing

def run_static_ananlysis(file_path: str) -> typing.Dict:
    '''Run static analysis on the given source code and return the results.'''
    try:
        result = subprocess.run(['pylint', file_path], capture_output=True, text=True)
        return{
            "analytical tools": "pylint",
            "output": result.stdout,
            "errors": result.stderr,
        }
    except Exception as e:
        return {
            "analytical tools": "pylint",
            "output": "",
            "errors": str(e),
        }
