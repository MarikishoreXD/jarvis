import streamlit as st
import pandas as pd
import random
import os
from datetime import datetime


# Excel knowledge file
KNOWLEDGE_FILE = "jarvis_conversations.xlsx"

# Excel chat history file
HISTORY_FILE = "jarvis_chat_history.xlsx"


# Page settings
st.set_page_config(
    page_title="JARVIS",
    page_icon="🤖"
)


# Title
st.title("🤖 JARVIS")

st.write(
    "Your simple Python AI assistant"
)


# Create conversation memory
if "messages" not in st.session_state:

    st.session_state.messages = []


# Function to get replies from Excel
def get_jarvis_reply(user_message):

    # Check Excel file
    if not os.path.exists(KNOWLEDGE_FILE):

        return "JARVIS knowledge file was not found."


    # Read Excel
    knowledge = pd.read_excel(
        KNOWLEDGE_FILE
    )


    # Remove empty rows
    knowledge = knowledge.dropna(
        subset=[
            "User_Message",
            "Jarvis_Response"
        ]
    )


    # Convert Excel data into strings
    knowledge["User_Message"] = (

        knowledge["User_Message"]

        .astype(str)

        .str.lower()

        .str.strip()

    )


    knowledge["Jarvis_Response"] = (

        knowledge["Jarvis_Response"]

        .astype(str)

        .str.strip()

    )


    # Clean user input
    message = (

        str(user_message)

        .lower()

        .strip()

    )


    # Find matching questions
    matching_answers = knowledge[

        knowledge["User_Message"]

        .apply(

            lambda question:

            question in message

        )

    ]


    # Give a random matching answer
    if not matching_answers.empty:

        return random.choice(

            matching_answers[

                "Jarvis_Response"

            ].tolist()

        )


    # Unknown replies
    unknown_answers = [

        "I am still learning about that.",

        "I don't understand completely.",

        "Can you explain it differently?",

        "Please teach me about that.",

        "Interesting question!"
    ]


    return random.choice(
        unknown_answers
    )
# Display previous chat
for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.write(
            message["content"]
        )


# Chat input
user_input = st.chat_input(
    "Talk with JARVIS..."
)


if user_input:


    # Save user message
    st.session_state.messages.append(

        {

            "role": "user",

            "content": user_input

        }

    )


    # Display user message
    with st.chat_message("user"):

        st.write(
            user_input
        )


    # Get answer from Excel
    jarvis_reply = get_jarvis_reply(
        user_input
    )


    # Save JARVIS reply
    st.session_state.messages.append(

        {

            "role": "assistant",

            "content": jarvis_reply

        }

    )


    # Display JARVIS reply
    with st.chat_message(
        "assistant"
    ):

        st.write(
            jarvis_reply
        )


    # Create chat-history data
    new_data = pd.DataFrame(

        {

            "Date": [

                datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                )

            ],

            "User Message": [

                user_input

            ],

            "JARVIS Reply": [

                jarvis_reply

            ]

        }

    )


    # Add chat to history Excel
    if os.path.exists(
        HISTORY_FILE
    ):

        old_data = pd.read_excel(
            HISTORY_FILE
        )


        all_data = pd.concat(

            [

                old_data,

                new_data

            ],

            ignore_index=True

        )


    else:

        all_data = new_data


    # Save conversation history
    all_data.to_excel(

        HISTORY_FILE,

        index=False

    )
