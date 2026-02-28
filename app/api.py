from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import tempfile
import os

from app.embedding_dedup import extract_functions_semantic, deduplicate_embeddings
from app.ingest import read_code
from app.parser import extract_functions, line_counter
from app.compressor import compress_code
from app.static_review import run_static_ananlysis
from app.llm_review import llm_review
from app.feedback import feedback

app = FastAPI()

templates = Jinja2Templates(directory="templates")

@app.get("/dashboard", response_class=HTMLResponse)
def read_root(request: Request):
    '''Render the home page with upload form.'''
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/review/")
async def review_code(file: UploadFile = File(...)):
    '''Upload a code file and get a review report.'''
    # Save uploaded file to a temporary location
    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tmp_file:
        content = await file.read()
        tmp_file.write(content)
        tmp_file_path = tmp_file.name

    try:
        # Step 1: Ingest code
        code = read_code(tmp_file_path)

        # Step 2: Parse code
        functions = extract_functions(code)
        lines_of_code = line_counter(code)

        # Step 3: Compress code (optional)
        functions_data = extract_functions_semantic(code)
        unique_funcs, duplicates = deduplicate_embeddings(functions_data)
        compressed_code = compress_code(code)
        compressed_code = "\n\n".join(f["code"] for f in unique_funcs)
        print("DUPLICATES FOUND:", duplicates)

        # Step 4: Run static analysis
        static_analysis_results = run_static_ananlysis(tmp_file_path)

        # Step 5: Run LLM review
        llm_review_results = llm_review(compressed_code)

        # Step 6: Generate feedback
        feedback_report = feedback(
            functions,
            lines_of_code,
            static_analysis_results,
            llm_review_results,
            duplicate_info=duplicates
        )

        return feedback_report
    finally:
        # Clean up temporary file
        os.remove(tmp_file_path)
