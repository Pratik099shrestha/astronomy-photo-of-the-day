import streamlit as st
import requests

# Prepare API key and url
api_key = "zotVumPC8uusnfABNbqJjpm1DtdIk7G0x0aHf9Xm"
url = f"https://api.nasa.gov/planetary/apod?api_key={api_key}"

# Get the request data as a dictionary
response = requests.get(url)
data = response.json()

# Extract the image title, url, and explanation
title = data.get("title", "Title not available")
image_url = data.get("url", "")
explanation = data.get("explanation", "Explanation not available")

# Download the image if the URL is valid
if image_url:
    image_filepath = "img.jpg"
    image_response = requests.get(image_url)
    with open(image_filepath, 'wb') as file:
        # The content property contains the binary data of the image, which is what you want to save.
        file.write(image_response.content)

    # Streamlit display
    st.title(title)
    st.image(image_filepath)
    st.write(explanation)
else:
    st.write("Image URL not available.")
