import streamlit as st
from chatbot_backend import chatbot
from langchain_core.messages import HumanMessage
from langchain_core.globals import set_debug, set_verbose

CONFIG = {'configurable': {'thread_id': 'thread-1'}}

def extract_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        )
    return str(content)


set_debug(True)

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

for message in st.session_state['message_history']:
    with st.chat_message(message['role']):
        st.text(message['content'])

user_input = st.chat_input('Type Here')

if user_input:

    st.session_state['message_history'].append({'role': 'user', 'content': user_input})
    with st.chat_message('user'):
        st.text(user_input)


    # response = chatbot.invoke({'messages': [HumanMessage(content=user_input)]}, config=CONFIG)

    # print(response)

    # ai_message = extract_text(response['messages'][-1].content)

    # st.session_state['message_history'].append({'role': 'assistent', 'content': ai_message})
    with st.chat_message('assistant'):
        ai_message = st.write_stream(
            extract_text(message_chunk.content)
            for message_chunk, _metadata in chatbot.stream(
                {'messages': [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode='messages'
            )
        )
        
        st.session_state['message_history'].append({'role': 'assistent', 'content': ai_message})
        # st.text(parsedMessage)