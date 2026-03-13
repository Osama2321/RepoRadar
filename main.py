import os
import tempfile
import shutil
import git
import nbformat

from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from analyzer.groq_client import analyze_code_with_groq

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


# ---------------------------
# Get Python + Notebook files
# ---------------------------

def get_code_files(repo_path):

    code_files = []

    for root, dirs, files in os.walk(repo_path):

        for file in files:

            if file.endswith(".py") or file.endswith(".ipynb"):

                code_files.append(os.path.join(root, file))

    return code_files


# ---------------------------
# Extract code from notebook
# ---------------------------

def extract_code_from_notebook(path):

    try:

        nb = nbformat.read(path, as_version=4)

        code = ""

        for cell in nb.cells:

            if cell.cell_type == "code":

                code += cell.source + "\n"

        return code

    except Exception:

        return ""


# ---------------------------
# Parse AI response
# ---------------------------

def parse_ai_report(text):

    bugs = []
    security = []
    smells = []
    improvements = []
    summary = ""

    section = None

    for line in text.split("\n"):

        line = line.strip()

        if line.startswith("BUGS"):
            section = "bugs"

        elif line.startswith("SECURITY"):
            section = "security"

        elif line.startswith("CODE_SMELLS"):
            section = "smells"

        elif line.startswith("IMPROVEMENTS"):
            section = "improvements"

        elif line.startswith("SUMMARY"):
            section = "summary"

        elif line.startswith("-"):

            if section == "bugs":
                bugs.append(line)

            elif section == "security":
                security.append(line)

            elif section == "smells":
                smells.append(line)

            elif section == "improvements":
                improvements.append(line)

        else:

            if section == "summary":

                summary += line + " "

    return bugs, security, smells, improvements, summary


# ---------------------------
# Analyze repository
# ---------------------------

def analyze_repository(repo_url):

    repo_path = tempfile.mkdtemp(prefix="repo_")

    bugs_total = 0
    security_total = 0
    smells_total = 0

    file_reports = {}

    try:

        git.Repo.clone_from(repo_url, repo_path)

        code_files = get_code_files(repo_path)

        if not code_files:

            return 0,0,0,0,{"No Code Found":"Repo has no python or notebook files"}

        for file in code_files[:5]:

            try:

                if file.endswith(".py"):

                    with open(file,"r",encoding="utf-8",errors="ignore") as f:

                        code = f.read()

                elif file.endswith(".ipynb"):

                    code = extract_code_from_notebook(file)

                else:

                    continue


                ai_report = analyze_code_with_groq(code[:3000])

                bugs, security, smells, improvements, summary = parse_ai_report(ai_report)

                file_reports[file] = {
                    "bugs": bugs,
                    "security": security,
                    "smells": smells,
                    "improvements": improvements,
                    "summary": summary
                }

                bugs_total += len(bugs)
                security_total += len(security)
                smells_total += len(smells)

            except Exception as e:

                file_reports[file] = {"summary": str(e)}

    except Exception as e:

        return 0,0,0,0,{"Error":str(e)}

    finally:

        shutil.rmtree(repo_path,ignore_errors=True)


    score = max(0,100 - (bugs_total*2 + security_total*5 + smells_total))

    return bugs_total,security_total,smells_total,score,file_reports


# ---------------------------
# Home page
# ---------------------------

@app.get("/",response_class=HTMLResponse)
async def home(request:Request):

    return templates.TemplateResponse(
        "index.html",
        {
            "request":request,
            "report":None
        }
    )


# ---------------------------
# Analyze endpoint
# ---------------------------

@app.post("/analyze",response_class=HTMLResponse)
async def analyze(request:Request,repo_url:str=Form(...)):

    bugs,security,smells,score,file_reports = analyze_repository(repo_url)

    return templates.TemplateResponse(
        "index.html",
        {
            "request":request,
            "report":True,
            "bugs":bugs,
            "security":security,
            "smells":smells,
            "score":score,
            "file_reports":file_reports
        }
    )