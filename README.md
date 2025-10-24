# AI Resume Screener

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT) [![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/) [![spaCy](https://img.shields.io/badge/spaCy-3.8+-green.svg)](https://spacy.io/) [![pdfplumber](https://img.shields.io/badge/pdfplumber-0.11+-orange.svg)](https://github.com/jsvine/pdfplumber) [![python-docx](https://img.shields.io/badge/python--docx-1.2+-red.svg)](https://python-docx.readthedocs.io/)

Automate your resume screening process with AI-powered analysis.

## Table of Contents

- [Project Overview](#project-overview)
- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [How to Use](#how-to-use)
- [Example JSON Output](#example-json-output)
- [Contributing](#contributing)
- [License](#license)
- [Author](#author)

## Project Overview

The AI Resume Screener is designed to streamline the resume screening process for HR professionals and recruiters. By leveraging advanced natural language processing techniques, the tool automatically extracts relevant information from resumes and compares it against job requirements to provide a quick match score. This helps in efficiently filtering candidates, saving time and reducing bias in the initial screening phase.

Key components of the project:

- **Parser Module**: Handles text extraction from PDF and DOCX files.
- **Extractor Module**: Uses spaCy to identify and extract candidate details and skills.
- **Scorer Module**: Analyzes job descriptions and calculates match scores.
- **Main Script**: Orchestrates the entire process and outputs results in JSON format.

This project is open-source and can be extended for additional features like integration with ATS systems or support for more file formats.

AI Resume Screener is a command-line tool built with Python that automates the initial resume screening process. It parses resume files in PDF and DOCX formats, extracts key candidate information using natural language processing, compares skills against job descriptions, and generates a match score with detailed analysis saved to a JSON file.

## Key Features

- **Multi-format Support**: Parses resumes in PDF and DOCX formats
- **NLP-Powered Extraction**: Uses spaCy to extract candidate's name, email, phone number, and technical skills
- **Job Description Analysis**: Identifies required skills from job description input
- **Match Scoring**: Calculates a percentage match score by comparing resume skills with job requirements
- **JSON Output**: Saves comprehensive analysis including score and extracted details to a structured JSON file

## Tech Stack

- **Python** - Core programming language
- **spaCy** - Natural language processing library
- **pdfplumber** - PDF text extraction
- **python-docx** - DOCX text extraction

## Installation

Follow these steps to set up the AI Resume Screener on your local machine:

1. **Clone the repository**:
   ```bash
   git clone https://github.com/raushan728/ai-resume-screener.git
   cd ai-resume-screener
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Download the spaCy model**:
   ```bash
   python -m spacy download en_core_web_sm
   ```

## How to Use

Run the tool using the following command:

```bash
python main.py --resume <path_to_resume> --jd <path_to_jd>
```

- `<path_to_resume>`: Path to the resume file (PDF or DOCX)
- `<path_to_jd>`: Path to the job description file (text file)

Example:
```bash
python main.py --resume sample_resume.pdf --jd job_description.txt
```

The analysis will be displayed in the console and saved to a JSON file named after the resume file.

## Example JSON Output

```json
{
    "fileName": "sample_resume.pdf",
    "candidateInfo": {
        "name": "John Doe",
        "email": "john.doe@example.com",
        "phone": "+91 9876543210"
    },
    "analysis": {
        "matchScore": "75.0%",
        "foundSkills": [
            "Python",
            "SQL",
            "Git",
            "Data Analysis"
        ]
    }
}
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Created by [Raushan Singh](mailto:raushansinghrajpoot687@gmail.com)
