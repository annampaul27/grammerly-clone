# NeuroCorrect AI – Grammarly Clone

NeuroCorrect AI is an AI-powered writing assistant inspired by Grammarly. It helps users improve their writing by automatically correcting grammar, spelling, punctuation, and sentence structure errors using advanced Natural Language Processing (NLP) and pre-trained transformer models.

## Features

* Grammar Correction
* Spelling Error Detection
* Punctuation Correction
* Writing Clarity Improvement
* Side-by-Side Text Comparison
* Copy Corrected Text
* Download Corrected Output
* Modern Grammarly-Inspired UI
* Fast AI-Powered Text Processing

## Tech Stack

* Python
* Streamlit
* Hugging Face Transformers
* PyTorch
* Natural Language Processing (NLP)

## Project Structure

```text
grammerly-clone/
│
├── app.py
├── requirements.txt
├── README.md
└── assets/
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/annampaul27/grammerly-clone.git
cd grammerly-clone
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## How It Works

1. Enter or paste text into the input box.
2. Click **Correct Text**.
3. The AI model analyzes grammar, spelling, and sentence structure.
4. Corrected text is displayed instantly.
5. Download or copy the corrected content.

## Example

### Input

```text
Yesterday i go to the market and buyed some fruits.
```

### Output

```text
Yesterday, I went to the market and bought some fruits.
```

## Future Enhancements

* Multi-language Support
* PDF Upload and Correction
* DOCX Upload and Correction
* Writing Score
* Tone Analysis
* Error Highlighting
* User Authentication
* Correction History
* Real-Time Suggestions

## Deployment

The project can be deployed on:

* Streamlit Community Cloud   https://grammerly-clone-4ahopcds64tgtzgjx7c8rh.streamlit.app/
* Hugging Face Spaces
* Render
* Railway
* AWS
* Google Cloud

## Author

**Anna M Paul**
MSc Computer Science (Data Analytics)

## License

This project is developed for educational and learning purposes.
