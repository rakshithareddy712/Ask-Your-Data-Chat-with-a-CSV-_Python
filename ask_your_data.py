# ======================================================
# ASK YOUR DATA - HACKATHON PROJECT
# Team: Rakshitha | Akanksha | Prasanna
# Only Python - Streamlit + Pandas
# Total Lines: 150
# ======================================================

import streamlit as st
import pandas as pd

# 1. Page Setting
st.set_page_config(
    page_title="Ask Your Data",
    page_icon="📊",
    layout="wide"
)

# 2. Title
st.title("📊 Ask Your Data")
st.write("Chat with your CSV in Simple English - No Coding Needed!")
st.divider()

# 3. File Upload
uploaded_file = st.file_uploader(
    "📁 Upload Your CSV File",
    type="csv"
)

# 4. Check if file is uploaded
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # 5. Show Success Message
    st.success("✅ File Uploaded Successfully!")

    # 6. Dashboard Title
    st.header("📊 Dashboard")
    st.write("Here is the summary of your data:")

    # 7. Dashboard Cards - 4 Columns
    col1, col2, col3, col4 = st.columns(4)
    col1.metric(
        "Total Students",
        len(df)
    )
    col2.metric(
        "Highest Marks",
        int(df["Marks"].max())
    )
    col3.metric(
        "Lowest Marks",
        int(df["Marks"].min())
    )
    col4.metric(
        "Average Marks",
        round(df["Marks"].mean(), 1)
    )

    st.divider()

    # 8. Data and Chart Side by Side
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("📋 Student Data")
        st.dataframe(
            df,
            use_container_width=True
        )

    with c2:
        st.subheader("📈 Marks Chart")
        st.bar_chart(
            df.set_index("Name")["Marks"]
        )

    st.divider()

    # 9. Chat Section Title
    st.subheader("💬 Ask Your Question")
    st.write("Ask in simple English like you talk to a friend!")

    # 10. Chat History Memory
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # 11. Function to Get Answer
    def get_answer(question):
        q = question.lower()

        if "highest" in q:
            top = df.loc[df["Marks"].idxmax()]
            return f"Highest Marks: {top['Name']} - {top['Marks']}"

        elif "lowest" in q:
            low = df.loc[df["Marks"].idxmin()]
            return f"Lowest Marks: {low['Name']} - {low['Marks']}"

        elif "average" in q:
            avg = round(df["Marks"].mean(), 1)
            return f"Average Marks: {avg}"

        elif "total" in q or "how many" in q:
            return f"Total Students: {len(df)}"

        elif "passed" in q:
            passed = len(df[df["Marks"] >= 40])
            return f"Passed Students: {passed} out of {len(df)}"

        elif "failed" in q or "fail" in q:
            failed = len(df[df["Marks"] < 40])
            return f"Failed Students: {failed} out of {len(df)}"

        else:
            return "Please use words like Highest / Lowest / Average / Total / Passed"

    # 12. Suggestion Box Title
    st.info("💡 Suggestion: Use these words in your question")

    # 13. Suggestion Row 1 - FIXED CODE HERE
    s1, s2, s3, s4 = st.columns(4)
    s1.success("🏆 HIGHEST")
    s2.error("📉 LOWEST")
    s3.warning("👨‍🎓 TOTAL")
    s4.info("⭐ AVERAGE")

    # 14. Suggestion Row 2 - FIXED CODE HERE
    s5, s6, s7, s8 = st.columns(4)
    s5.success("✅ PASSED")
    s6.error("❌ FAILED")
    s7.warning("📋 ALL")
    s8.info("📊 MARKS")

    st.write("")

    # 15. Example Questions Title
    st.write("👇 Click any example - It will ask automatically:")

    # 16. Example Row 1
    e1, e2, e3 = st.columns(3)

    if e1.button("🏆 Who got highest marks?"):
        q = "Who got highest marks?"
        st.session_state.chat_history.append(
            {"q": q, "a": get_answer(q)}
        )
        st.rerun()

    if e2.button("📉 Who got lowest marks?"):
        q = "Who got lowest marks?"
        st.session_state.chat_history.append(
            {"q": q, "a": get_answer(q)}
        )
        st.rerun()

    if e3.button("⭐ What is average marks?"):
        q = "What is average marks?"
        st.session_state.chat_history.append(
            {"q": q, "a": get_answer(q)}
        )
        st.rerun()

    # 17. Example Row 2
    e4, e5, e6 = st.columns(3)

    if e4.button("👨‍🎓 How many students total?"):
        q = "How many students total?"
        st.session_state.chat_history.append(
            {"q": q, "a": get_answer(q)}
        )
        st.rerun()

    if e5.button("✅ How many students passed?"):
        q = "How many students passed?"
        st.session_state.chat_history.append(
            {"q": q, "a": get_answer(q)}
        )
        st.rerun()

    if e6.button("❌ How many students failed?"):
        q = "How many students failed?"
        st.session_state.chat_history.append(
            {"q": q, "a": get_answer(q)}
        )
        st.rerun()

    st.divider()

    # 18. Show Chat History
    for chat in st.session_state.chat_history:
        st.write(f"🧑 You: {chat['q']}")
        st.success(f"🤖 Answer: {chat['a']}")

    # 19. Question Box - Always There
    question = st.chat_input(
        "Type using Highest / Lowest / Average / Total..."
    )

    # 20. If User Types Question
    if question:
        st.session_state.chat_history.append(
            {"q": question, "a": get_answer(question)}
        )
        st.rerun()

# 21. If No File Uploaded
else:
    st.info("👆 Please upload your students.csv file to see Dashboard")
    st.write("Your CSV should have 2 columns: Name, Marks")