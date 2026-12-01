📝 Spell Checker App

1.Project Overview

The Spell Checker App is a Python-based application developed using Streamlit and TextBlob. It helps users identify spelling mistakes in text and provides suggestions for correcting incorrectly spelled words.

The application also displays corrected text and allows users to download the corrected result.

2.Features

- Enter or paste text into the application.
- Detect spelling mistakes automatically.
- Display suggested correct words.
- Generate corrected text using TextBlob.
- Download corrected text as a text file.
- Simple and user-friendly interface.

3.Technologies Used

- Python
- Streamlit
- TextBlob
- Regular Expressions (re)

4.Installation

Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Step 2: Open the Project Folder

```bash
cd spell-checker
```

Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

Step 4: Download TextBlob Corpora

```bash
python -m textblob.download_corpora
```

Step 5: Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

5.Project Structure

```text
spell-checker/
│
├── app.py
├── requirements.txt
└── README.md
```

6.How It Works

1. The user enters text in the input box.
2. TextBlob processes the entered words.
3. The application identifies words whose spelling correction differs from the original.
4. Suggested corrections are displayed.
5. The application generates corrected text.
6. Users can download the corrected text.

7.Python Libraries

**Streamlit:** Used to create the web-based user interface.

**TextBlob:** Used for spelling correction and natural language processing.

**Regular Expressions:** Used to identify words in the entered text.

8.Future Improvements

- Real-time spelling error highlighting.
- Levenshtein distance-based word similarity.
- Multiple correction suggestions ranked by similarity.
- Support for additional languages.

9.Author

Developed as part of a Python Developer Internship.