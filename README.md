# Milestone 2: Streamlit Data Workbench

## Project Overview

This project is a Streamlit data workbench for exploring SQLite and CSV data. It extends the Milestone 1 idea by adding an editable SQL query window for SQLite tables and a pandas-based explorer for previewing, summarizing, and charting datasets.

The app uses a repository pattern so the Streamlit interface does not directly read SQLite or CSV files. File access and data operations live in `repositories.py`.

## Features

- SQLite table selection
- Automatically generated starter SQL query
- Editable SQL query text area
- SQL query execution with readable error messages
- CSV preview with a clear explanation that direct SQL over CSV is not supported in this version
- Pandas dataset preview
- Row and column counts
- Column list
- `describe()` summary statistics
- Column value counts
- Chart for numeric or categorical columns
- Relative file paths for Streamlit Community Cloud deployment

## Project Structure

```text
.
├── .gitignore
├── app.py
├── repositories.py
├── requirements.txt
├── README.md
├── REFLECTION.md
├── screenshots
│   └── app-home.png
└── data
    ├── student_courses.csv
    └── student_workbench.db
```

## Setup Instructions

1. Clone this repository.
2. Create and activate a virtual environment.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

## How to Run Locally

```bash
streamlit run app.py
```

After Streamlit starts, open the local URL shown in the terminal.

## Deployment Instructions

1. Push all project files to a GitHub repository.
2. Confirm that `data/student_workbench.db`, `data/student_courses.csv`, and `requirements.txt` are included.
3. Go to Streamlit Community Cloud.
4. Create a new app from the GitHub repository.
5. Set the main file path to:

```text
app.py
```

6. Deploy the app.

The project uses relative paths, so the deployed version should run without local path edits.

## Screenshots

![Milestone 2 Streamlit Data Workbench screenshot](screenshots/app-home.png)

## Deployed App URL

Add Streamlit Community Cloud URL here:

```text
https://your-app-url.streamlit.app
```
