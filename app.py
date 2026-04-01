import streamlit as st
import requests

st.set_page_config(page_title="AI Study Helper Bot", layout="wide")

st.title("📚 AI Study Helper Bot")

# ---------------- FILE UPLOAD ---------------- #
uploaded_file = st.file_uploader("Upload your file", type=["pdf", "png", "jpg", "jpeg", "mp3", "wav"])

if uploaded_file is not None:
    
    st.info("Uploading and processing file...")

    try:
        response = requests.post(
            "http://127.0.0.1:8000/upload",
            files={"file": (uploaded_file.name, uploaded_file.getvalue())}
        )

        # ---------------- RESPONSE HANDLING ---------------- #
        if response.status_code == 200:
            try:
                data = response.json()

                # 🔴 Backend returned error
                if "error" in data:
                    st.error(f"❌ {data['error']}")
                
                else:
                    # ✅ Summary
                    st.subheader("📌 Summary")
                    st.write(data.get("summary", "No summary available"))

                    # ✅ Topics
                    st.subheader("📚 Topics")
                    st.write(data.get("topics", "No topics available"))

                    # ✅ Quiz
                    st.subheader("🧠 Quiz")
                    st.write(data.get("quiz", "No quiz available"))

            except Exception as e:
                st.error("❌ Failed to decode backend response")
                st.code(response.text)

        else:
            st.error(f"❌ Backend Error: {response.status_code}")
            st.code(response.text)

    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to backend. Make sure FastAPI is running on port 8000.")

# ---------------- CHAT SECTION ---------------- #
st.markdown("---")
st.subheader("💬 Ask a question")

query = st.text_input("Type your question here...")

if query:
    try:
        chat_response = requests.get(
            "http://127.0.0.1:8000/chat",
            params={"query": query}
        )

        if chat_response.status_code == 200:
            try:
                answer = chat_response.json().get("answer", "No response")
                st.success(answer)
            except:
                st.error("Invalid chat response")
                st.code(chat_response.text)
        else:
            st.error("Chat backend failed")
            st.code(chat_response.text)

    except requests.exceptions.ConnectionError:
        st.error("Backend not running. Start FastAPI server.")