import streamlit as st
from bolg_creation.crew import bolg_creation

st.set_page_config(page_title="AI Blog Generator", layout="centered")

st.title("🚀 AI Blog Creation Crew")
st.write("Enter a topic below, and my agents will research and write a blog for you.")

# User Input
topic = st.text_input("What should the blog be about?", placeholder="e.g., AI Agents in coding")

if st.button("Generate Blog"):
    if topic:
        with st.spinner('Agents are working... please wait.'):
            try:
                # Prepare the inputs for your crew
                inputs = {
                    'topic': topic
                }
                
                # Run the Crew
                result = bolg_creation().crew().kickoff(inputs=inputs)
                
                # Display results
                st.success("✅ Blog Generated Successfully!")
                st.markdown("### Final Output")
                st.markdown(result.raw)
                
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter a topic first.")