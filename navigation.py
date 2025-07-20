import streamlit as st

def main():
    st.sidebar.title("Navigation")
    tab = st.sidebar.radio("Go to", ["Home", "About", "Data"])

    if tab == "Home":
        st.header("Home")
        st.write("Welcome to the Home tab!")
    elif tab == "About":
        st.header("About")
        st.write("This is the About tab.")
    elif tab == "Data":
        st.header("Data")
        st.write("Here you can display your data.")