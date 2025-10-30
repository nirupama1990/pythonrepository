import streamlit as st
import pandas as pd
st.text("Hello, Streamlit!")
st.text("Hello, Streamlit!")
st.text("TKREC IT")
st.button("Click Me")
st.image("./images/img.webp")
data = {
  "employees": [
    {
      "firstName": "John",
      "lastName": "Doe",
      "age": 30,

      "skills": ["JavaScript", "HTML", "CSS"]
    },
    {
      "firstName": "Anna",
      "lastName": "Smith",
      "age": 25,

      "skills": ["Python", "SQL"]
    }
  ],
  "location": {
    "city": "New York",
    "country": "USA"
  }
}
st.dataframe(data)
st.json(data)
st.table(data)