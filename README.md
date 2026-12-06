# CATSO English Final Round Trainer

A unified Streamlit app for Grade 2 and Grade 4 preparation and practice tests.

## Start the app

From this project folder, install the dependency and run the root launcher:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The dashboard first shows Grade 2 and Grade 4 cards. After choosing a grade, open its Preparation or Practice Test & Blueprint card. Each mock contains 30 questions: exactly 12 questions taken from that grade's official syllabus and 18 newly authored questions mapped to the same grade's skills. The Grade 2 mock bank contains 95 questions (38 official, 57 new); the Grade 4 bank contains 180 (72 official, 108 new). New authored questions are distinct from their grade's Preparation questions.

Before each mock, choose 10, 15, 20, 25, or 30 minutes. The next attempt avoids the question IDs used in the immediately preceding attempt when selecting its questions. Grade-specific code and question banks remain isolated in the `grade2` and `grade4` packages.
