import streamlit as st
import spacy
from spacy import displacy

# Set page configuration
st.set_page_config(page_title="NER Entity Visualizer", page_icon="🏷️", layout="wide")

# Load the spaCy model with caching to prevent reloading on every click
@st.cache_resource
def load_model():
    return spacy.load("en_core_web_sm")

nlp = load_model()

# --- UI Sidebar ---
st.sidebar.title("Settings")
st.sidebar.info("This app uses spaCy's 'en_core_web_sm' model to identify entities like people, places, and dates.")

# --- Main UI ---
st.title("🏷️ Named Entity Recognition (NER)")
st.markdown("Type a sentence below to extract and visualize entities in real-time.")

# User Input
default_text = "Virat Kohli was born in Delhi and plays cricket for India."
user_input = st.text_area("Input Text:", value=default_text, height=150)

if st.button("Analyze Text"):
    if user_input.strip() == "":
        st.warning("Please enter some text first.")
    else:
        doc = nlp(user_input)

        # 1. Visualizer Section
        st.subheader("Entity Visualization")
        # Generate the displaCy HTML
        html = displacy.render(doc, style="ent")
        # Display the HTML in Streamlit
        st.write(html, unsafe_allow_html=True)

        st.divider()

        # 2. Table Section
        st.subheader("Entity Details")
        if doc.ents:
            entities_data = [
                {"Entity": ent.text, "Label": ent.label_, "Description": spacy.explain(ent.label_)}
                for ent in doc.ents
            ]
            st.table(entities_data)
        else:
            st.info("No entities found in this text.")

# Footer
st.markdown("---")
st.caption("Built with ❤️ using Streamlit and spaCy")
