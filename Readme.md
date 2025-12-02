# Web-based SPSS Features with FastAPI

## Project Overview
This project provides a **web-based SPSS feature suite** using **FastAPI**. Users can access statistical functions via a browser. Access is controlled via **API keys**. Users can upload Excel or CSV files, perform statistical analyses, and receive result files automatically.

Available functions:
1. **Reliability Analysis (Cronbach's Alpha)**
2. **Data Transformation**
3. **Merge Columns**
4. **One-Sample T-Test**
5. **Independent T-Test**
6. **Paired T-Test**

---

## Project Structure

    My_fastapi/
    │ main.py # FastAPI main application
    │ auth.py # API key authentication
    │ utils/ # SPSS feature modules
    │       ├ SPSS_base.py # Base class for all SPSS functions
    │       ├ SPSS_reliability.py
    │       ├ SPSS_transformation.py
    │       ├ SPSS_merge_columns.py
    │       ├ SPSS_one_sample.py
    │       ├ SPSS_independent.py
    │       └ SPSS_paired.py
    │ templates/
    │       ├ index.html # API key input page
    │       └ SPSS_functions.html # Feature selection & file upload page
    │ static/ # Optional CSS/JS
    │ uploads/ # Uploaded files
    │ outputs/ # Result files
---

## Installation

1. Create a virtual environment (recommended with **conda**):

    ```bash
    conda create -n My_fastapi python=3.10
    conda activate My_fastapi
    Install required packages:
    ```
2. Setting env

    ```bash
    pip install -r requirements.txt
    ```
3. Run the program

    ```bash
    python main.py
    Open the browser and go to:
    ```


Enter a valid API key:

SPSS → Grants access to all 6 SPSS functions

Topics → Reserved for future features (currently disabled)

After verification, you will enter the features page:

Select a feature

Upload an Excel/CSV file

Click Run

After execution:
The system returns a JSON response including the result file path
Output files are saved in the outputs/ directory

## Notes

Uploaded files must be in Excel or CSV format.

Function execution time depends on the file size.

Only authorized users with API keys should access the system.

If external users need access, ensure port 8000 is accessible through your firewall.

Example JSON Response

json
```
{
  "message": "reliability executed successfully",
  "output_file": "outputs/reliability_test.xlsx"
}
```
Extending the Project

Add new SPSS features:
Create a new module in utils/

Register it in utils/__init__.py

Add the option to the HTML dropdown in SPSS_functions.html

Add new API key permissions:

Modify the VALID_KEYS dictionary in auth.py