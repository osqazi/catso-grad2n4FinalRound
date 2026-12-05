# CATSO English Final Round Trainer

A unified Streamlit app for Grade 2 and Grade 4 preparation and practice tests.

## Start the app

From this project folder, install the dependency and run the root launcher:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The first screen has Grade 2 and Grade 4 cards. After choosing a grade, select Preparation or Practice Test & Blueprint. Each practice test contains 30 questions. Press **Start the mock test** to choose 10, 15, 20, 25, or 30 minutes; the countdown begins only after pressing **Start timed test**.

The grade-specific code is loaded as separate `grade2` and `grade4` packages, so each grade uses only its own preparation and mock question banks, including when multiple sessions are open. The question banks remain in those folders.