'''Feedback Generation Module'''
import typing

def feedback(
        functions,
        lines_of_code,
        static_analysis,
        llm_review,
        duplicate_info = None,
) -> typing.Dict:
    '''Generate feedback based on the analysis results.'''
    return {
        "Analysis Summary": {
            "Number of functions": len(functions),
            "Lines of code": lines_of_code,
        },
        "Duplicate Analysis": {
            "duplicate_count": len(duplicate_info or []),
            "duplicate_pairs": duplicate_info or [],
        },
        "Static Analysis": static_analysis,
        "LLM Review": llm_review,
    }

def generate_readable_report(report: typing.Dict[str, typing.Any]) -> str:
    """Create a readable report."""

    summary = report["Analysis Summary"]
    static_out = report["Static Analysis"]["output"]
    llm_out = report["LLM Review"]["llm_review"]

    readable_output = []
    readable_output.append("=" * 50)
    readable_output.append("AUTOMATED CODE REVIEW REPORT")
    readable_output.append("=" * 50)

    readable_output.append("\n SUMMARY")
    readable_output.append(f"• Functions detected : {summary['Number of functions']}")
    readable_output.append(f"• Lines of code      : {summary['Lines of code']}")

    readable_output.append("\n STATIC ANALYSIS (pylint)")
    readable_output.append(static_out.strip())

    readable_output.append("\n LLM REVIEW")
    readable_output.append(llm_out)

    readable_output.append("\n" + "=" * 50)

    return "\n".join(readable_output)
