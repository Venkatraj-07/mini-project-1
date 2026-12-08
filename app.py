
import streamlit as st
import requests

API_URL = "http://127.0.0.1:5000"

st.set_page_config(
    page_title="Student Feedback System",
    page_icon="🎓"
)

st.title("🎓 Student Feedback Management System")

st.write("Submit your feedback below.")

# Feedback form
with st.form("feedback_form"):

    name = st.text_input("Student Name")

    department = st.selectbox(
        "Department",
        ["Computer Science", "Information Technology",
         "Electronics", "Mechanical", "Civil"]
    )

    rating = st.slider(
        "Rate our institution",
        1, 5, 3
    )

    comments = st.text_area("Your Feedback")

    submit = st.form_submit_button("Submit Feedback")

    if submit:

        if name.strip() and comments.strip():

            data = {
                "name": name,
                "department": department,
                "rating": rating,
                "comments": comments
            }

            try:
                response = requests.post(
                    f"{API_URL}/submit",
                    json=data,
                    timeout=5
                )

                if response.ok:
                    st.success(response.json()["message"])
                else:
                    st.error("Unable to submit feedback.")

            except requests.exceptions.RequestException:
                st.error("Backend is not running.")

        else:
            st.warning("Please enter your name and feedback.")

st.divider()

# Display submitted feedback
st.subheader("Submitted Feedback")

if st.button("View Feedback"):

    try:
        response = requests.get(
            f"{API_URL}/feedback",
            timeout=5
        )

        if response.ok:
            feedback_data = response.json()

            if feedback_data:
                for item in feedback_data:
                    with st.container(border=True):
                        st.write("**Name:**", item["name"])
                        st.write("**Department:**", item["department"])
                        st.write("**Rating:**", item["rating"], "/5")
                        st.write("**Feedback:**", item["comments"])
            else:
                st.info("No feedback submitted yet.")

    except requests.exceptions.RequestException:
        st.error("Backend is not running.")
