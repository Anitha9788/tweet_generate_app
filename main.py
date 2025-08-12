from langchain.chains import LLMChain
from langchain_core.prompts import PromptTemplate
# Set Google API key before using Gemini model
import os
os.environ['GOOGLE_API_KEY'] =  "AIzaSyCuLPEqF7FSbJ5gHfuLaxwX-LijEAGI9WY"

# Create prompt template for generating tweets

tweet_template = "Give me {number} tweets on {topic}"

tweet_prompt = PromptTemplate(template = tweet_template, input_variables = ['number', 'topic'])

# Import Gemini model
from langchain_google_genai import ChatGoogleGenerativeAI


# Create Gemini model instance
gemini_model = ChatGoogleGenerativeAI(model = "gemini-1.5-flash-latest")

# Create LLM chain using the prompt template and Gemini model
tweet_chain = tweet_prompt | gemini_model
#response = tweet_chain.invoke({"number" : 10, "topic" : "Road Safety"})
#print(response.content)



import streamlit as st
st.header("Tweet Generator")
st.subheader("Generate tweets using AI")
topic = st.text_input("Enter a topic for the tweets:")
number = st.number_input("Enter the number of tweets to generate:", min_value=1, max_value=10, value=1, step=1)
if st.button("Generate Tweets"):
    tweets = tweet_chain.invoke({"number": number, "topic": topic})
    st.write(tweets.content)

