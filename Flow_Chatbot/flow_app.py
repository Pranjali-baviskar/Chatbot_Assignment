import streamlit as st
from Flow_Chatbot.chatbot_flow import steps

def run_flow_chatbot():
    # Initialize session state
    if "current_step" not in st.session_state:
        st.session_state.current_step = 0
    if "answers" not in st.session_state:
        st.session_state.answers = {}

    current = st.session_state.current_step
    answers = st.session_state.answers

    if current >= len(steps):
        st.success("All steps completed! Here’s the summary:")

        for k, v in answers.items():
            st.write(f"**{k.capitalize()}**: {v}")

        # Reset flow button
        if st.button("Reset Flow"):
            st.session_state.current_step = 0
            st.session_state.answers = {}
            st.rerun()

    else:
        step = steps[current]
        st.write(f"**Step {current+1} of {len(steps)}**")
        user_input = st.text_input(step["question"], key=f"step_{step['id']}")

        if st.button("Next"):
            if step["validate"](user_input):
                answers[step["id"]] = user_input
                st.session_state.answers = answers
                st.session_state.current_step += 1
                st.rerun()
            else:
                st.error(step["error"])

if __name__ == "__main__":
    run_flow_chatbot()
