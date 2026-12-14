import streamlit as st
from data.challenges import challenge_1, challenge_2



def show_challenge():

    if "challenge_number" not in st.session_state:
        st.session_state.challenge_number = 1

    if "challenge_answers" not in st.session_state:
        st.session_state.challenge_answers = {}

    if "challenge_submitted" not in st.session_state:
        st.session_state.challenge_submitted = False

    number = st.session_state.challenge_number

    questions = challenge_1 if number == 1 else challenge_2

    st.title(f"🧪 CHALLENGE 00{number}")

    if number == 1:
        st.subheader("TOXICOLOGY KNOWLEDGE TEST")
    else:
        st.subheader("LABORATORY ANALYSIS")

    st.progress(
        len(st.session_state.challenge_answers) / len(questions),
        text="Answer all five questions"
    )

    for i, question in enumerate(questions):

        st.markdown(f"### Question {i + 1}")
        st.write(question["question"])

        answer = st.radio(
            "Choose your answer:",
            question["options"],
            key=f"challenge_{number}_q_{i}"
        )

        st.session_state.challenge_answers[i] = answer

    if st.button("SUBMIT ANSWERS", use_container_width=True):

        if len(st.session_state.challenge_answers) < len(questions):
            st.warning("Answer all questions first.")

        else:
            st.session_state.challenge_submitted = True
            st.rerun()

    if st.session_state.challenge_submitted:

        score = 0

        st.divider()
        st.title("📊 YOUR RESULTS")

        for i, question in enumerate(questions):

            user_answer = st.session_state.challenge_answers[i]

            if user_answer == question["answer"]:
                score += 1
                st.success(f"Question {i + 1}: Correct!")
            else:
                st.error(f"Question {i + 1}: Incorrect")
                st.write("Correct answer:", question["answer"])

            st.info(question["explanation"])

        st.metric("FINAL SCORE", f"{score} / 5")

        if score == 5:
            st.success("EXCELLENT SCIENTIFIC REASONING!")
        elif score >= 3:
            st.warning("GOOD WORK! KEEP INVESTIGATING.")
        else:
            st.error("MORE PRACTICE IS NEEDED.")

        if number == 1:

            if st.button("UNLOCK CHALLENGE 002 →"):
                st.session_state.challenge_number = 2
                st.session_state.challenge_answers = {}
                st.session_state.challenge_submitted = False
                st.rerun()

        else:

            st.success("BOTH CHALLENGES COMPLETED!")
