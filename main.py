import streamlit as st
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.write("Hello, Streamlit!, 12345")

code_example = """
def greet(name):
    print("Hello" + name + "!")
"""
st.code(code_example, language="python") # Display code with syntax highlighting

st.image(os.path.join(os.getcwd(), "static", "key.jpg"), width=300) # Image from local directory

df = pd.DataFrame({
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [24, 30, 22],
    'City': ['New York', 'Los Angeles', 'Chicago']
    })

st.dataframe(df) # Interactive table, editable

editable_date = st.data_editor(df) # Editable table returns edited DataFrame

st.table(editable_date) # Static table, not editable

st.subheader("The Metrics")
st.metric(label='total rows', value=len(df)) # Metric with delta
st.metric(label='Average age', value=round(df['Age'].mean(), 2))


st.subheader("The JSON and Dictonary")
my_dict = {
    'Name': 'Alice',
    'Age': 24,
    'City': 'New York',
    'skill': ['python', 'java', 'c++']
}
st.json(my_dict) # Display dictionary as JSON

st.write("Dictonary View :", my_dict) # Display dictionary as text


chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)

st.subheader("The Area Chart")
st.area_chart(chart_data) # Area chart

st.subheader("The Line Chart")
st.line_chart(chart_data) # Line chart

st.subheader("The Bar Chart")
st.bar_chart(chart_data) # Bar chart

st.subheader("The scatter Chart")
scatter_data = pd.DataFrame({
    'x': np.random.randn(100),
    'y': np.random.randn(100)
    }
)
st.scatter_chart(scatter_data) # Scatter chart

