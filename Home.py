import streamlit as st
import base64
from PIL import Image



# Set the page configuration
st.set_page_config(
    layout="wide",
    page_title='Unit Economics',
    page_icon=img
)

def about_us():
    st.markdown("<h1 style='text-align: center; color: #12ABDB; pb:4'>Unit Economics of LLMs</h1>", unsafe_allow_html=True)
    st.title("About the App")

    st.write("""
    Welcome to the "Unit Economics of LLMs" application! 

    Our mission is to provide enterprises with the tools they need to make informed decisions about the financial aspects of their GenAI initiatives. With the increasing adoption of large language models (LLMs) like GPT-4, Text Bison, etc. It's crucial to have a clear understanding of the unit economics involved in building GenAI projects.

    **Key Features:**
    - Calculate the cost associated with your GenAI projects on multiple hyperscalers.
    - Compare costs and performance across different platforms.
    - Gain insights into the financial aspects of your AI projects.

    Whether you're an AI Engineer, a project manager, or an executive, our application is designed to help you optimize your GenAI projects and maximize your return on investment.

    **How to Use the App:**
    1. Use the navigation bar on the left to access different sections of the app.
    2. Input your project details and hyperscaler choices.
    3. Let our app do the heavy lifting and provide you with cost estimates and insights.

    **Contact Us:**
    Have questions, feedback, or suggestions? We'd love to hear from you! 

    Thank you for choosing "Unit Economics of LLMs" for your GenAI cost assessment needs. We're excited to be part of your GenAI journey!
    """)

# Main Streamlit code
if __name__ == "__main__":
    about_us()

