# 🤖 JARVIS Chatbot

JARVIS is a simple chatbot created using Python and Streamlit.

JARVIS reads questions and answers from an Excel file, gives different responses, and stores the conversation history in another Excel file.

## Features

- Chat with JARVIS
- Gives different responses
- Reads knowledge from Excel
- Stores conversation history
- Simple Streamlit web interface

## Technologies Used

- Python
- Streamlit
- Pandas
- Excel

## Install Required Libraries

Open Command Prompt and run:

```bash
pip install streamlit pandas openpyxl
```

## How to Run the Program

1. Open the JARVIS project folder.

2. Click the folder address bar.

3. Type:

```text
cmd
```

4. Press **Enter**.

5. Run the program:

```bash
streamlit run app.py
```

6. JARVIS will automatically open in your web browser.

If it does not open, open:

```text
http://localhost:8501
```

To stop JARVIS, press:

```text
Ctrl + C
```

## Project Files

```text
Jarvis/
│
├── app.py
├── jarvis_conversations.xlsx
├── jarvis_chat_history.xlsx
└── README.md
```

## Excel Files

`jarvis_conversations.xlsx`

Stores JARVIS questions and answers.

`jarvis_chat_history.xlsx`

Stores conversations between the user and JARVIS.

## Developer

Created as a beginner Python chatbot project.
