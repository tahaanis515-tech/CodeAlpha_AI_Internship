import streamlit as st
import difflib

# 1. Page Configuration
st.set_page_config(page_title="AI FAQ Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 AI FAQ Chatbot")
st.markdown("##### *Built with Intelligent Fuzzy Text Matching*")
st.write("Ask any question about your CodeAlpha internship below!")
st.write("---")

# 2. Complete FAQ Knowledge Base
faq_data = {
    "what is codealpha?": "CodeAlpha is an online platform providing virtual internships and hands-on project experience for students to enhance their technical skills.",
    "how do i submit my tasks?": "You can submit your tasks by uploading your project code to GitHub and sharing the repository link along with a screen recording demo.",
    "when will i get my internship certificate?": "Certificates are generally issued within 7 to 10 working days after your final task submissions have been reviewed and approved.",
    "can i extend my internship deadline?": "Yes, if you need an extension due to exams or personal reasons, you can email the support team to request a deadline adjustment.",
    "what programming languages are covered?": "CodeAlpha offers internships in various domains including Python, Web Development, Java, Machine Learning, and Android Development.",
    "how can i contact support?": "You can reach out to CodeAlpha support directly through their official website contact form or via the official community channels."
}

# 3. Simple Text Preprocessing Function (No NLTK dependencies to corrupt!)
def preprocess_text(text):
    # Convert to lowercase and strip whitespace
    cleaned = text.lower().strip()
    # Remove basic punctuation symbols at the end
    for char in ["?", "!", ".", ","]:
        cleaned = cleaned.replace(char, "")
    return cleaned

# Pre-process the knowledge base keys for accurate indexing
faq_processed = {preprocess_text(q): q for q in faq_data.keys()}

# 4. Initialize Streamlit Session State for Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I am your AI assistant. Ask me anything about submissions, certificates, or deadlines!"}
    ]

# Display existing chat log bubbles dynamically
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# 5. Capture User Input from Chat Bar
if user_query := st.chat_input("Type your question here..."):
    
    with st.chat_message("user"):
        st.write(user_query)
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    # Process the incoming query
    processed_query = preprocess_text(user_query)
    processed_questions = list(faq_processed.keys())
    
    # Use fuzzy matching (cutoff handles spelling slips easily)
    matches = difflib.get_close_matches(processed_query, processed_questions, n=1, cutoff=0.4)
    
    if matches:
        best_processed_match = matches[0]
        original_question = faq_processed[best_processed_match]
        bot_response = faq_data[original_question]
    else:
        bot_response = "I couldn't quite find a match for that. Try asking about 'task submission', 'certificate date', or 'deadline extension'!"
        
    with st.chat_message("assistant"):
        st.write(bot_response)
    st.session_state.messages.append({"role": "assistant", "content": bot_response})