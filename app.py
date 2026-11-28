import streamlit as st

from graph import app



st.title(
"🤖 LangGraph Customer Bot"
)



question=st.text_input(
"Enter your question"
)



if st.button("Ask"):


    result=app.invoke(

    {
    "question":question
    }

    )


    st.write(
    "Category:",
    result["category"]
    )


    st.success(
    result["response"]
    )