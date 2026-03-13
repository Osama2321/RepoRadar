RepoRadar

AI Repository Doctor: Instantly analyze GitHub repositories for bugs, security issues, code smells, and improvements with AI-powered insights.

🚀 Elevator Pitch

AI-powered tool to analyze Python (.py) and Jupyter Notebook (.ipynb) files in GitHub repositories, detecting bugs, security vulnerabilities, code smells, and improvements, all in a clean interactive dashboard.

📖 About the Project

RepoRadar is inspired by the need for quick code quality assessment. Manual code review is slow, and developers often miss critical issues. This tool uses AI to automatically generate insights for Python and Jupyter Notebook files in repositories.

Key Learning

Integrated AI models with a code analysis pipeline

Built a dynamic web dashboard using Fastapi and Jinja2

Learned to handle large file uploads and streaming efficiently

Applied secure API management and environment variables


Challenges

Secure handling of API keys

Efficient processing of large files

Displaying multiple metrics per file in a clear and interactive way

⚡ Features

Detect bugs, security issues, and code smells

Suggest improvements for Python and notebook files

Interactive collapsible dashboard for easy viewing

Health Score to quickly assess overall repo quality

🛠 Built With

Languages: Python, HTML, CSS, JavaScript

Frameworks & Libraries: Fastapi, Jinja2

AI / NLP: GROQ API (or similar AI model for code analysis)

Platforms: GitHub, Web Browser

Databases / Storage: Local file storage, optional FAISS for indexing text chunks

APIs: Groq API for text/code summarization

Deployment / Cloud: Flask-compatible servers (Heroku, AWS EC2, Render)


💻 Getting Started

Follow these instructions to get RepoRadar running locally:

1. Clone the repository
git clone https://github.com/<your-username>/RepoRadar.git
cd RepoRadar

2. Create a virtual environment
python -m venv venv

3. Activate the virtual environment

Windows

venv\Scripts\activate

Mac/Linux

source venv/bin/activate

4. Install dependencies

pip install -r requirements.txt

5. Set environment variables

export GROQ_API_KEY='your_api_key_here'   # Mac/Linux
set GROQ_API_KEY='your_api_key_here'      # Windows

6. Run the application

python main.py

Open your browser and navigate to http://127.0.0.1:5000 to access RepoRadar.

📂 File Upload

Only Python (.py) and Jupyter notebooks (.ipynb) are currently supported.

Files are analyzed for bugs, security issues, code smells, and improvements.

🎯 Future Improvements

Support for additional languages (JavaScript, Java, C++)

Add real-time GitHub repo integration

More advanced code quality scoring and visualization

Export reports as PDF or Excel
