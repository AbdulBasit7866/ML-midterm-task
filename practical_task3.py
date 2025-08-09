import streamlit as st

st.set_page_config(page_title="Echo Chatbot", page_icon="💬")

if 'history' not in st.session_state:
    st.session_state.history = []

st.title("Simple Echo Chatbot")
st.write("Type a message and click **Send**. The app will echo back your message prefixed with a greeting.")

with st.form(key='chat_form', clear_on_submit=True):
    user_input = st.text_input("Your message", key='user_input')
    submit = st.form_submit_button("Send")
    if submit and user_input:
        reply = f"Hello! You said: {user_input}"
        st.session_state.history.append({"user": user_input, "bot": reply})

st.markdown("---")
st.subheader("Chat history")
if st.session_state.history:
    for turn in st.session_state.history:
        st.markdown(f"**You:** {turn['user']}") 
        st.markdown(f"**Bot:** {turn['bot']}" )
else:
    st.info("No messages yet. Start the conversation!")

st.markdown("---")
st.write("**Notes:** Run `streamlit run practical_task3.py` inside the activated virtual environment.")
