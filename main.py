import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv, find_dotenv
from decouple import config
from template import templates

# --- Load environment variables ---
load_dotenv(find_dotenv())
key = config("GEMINI_API_KEY")
base_path = config("GEMINI_BASE_PATH")

# --- Initialize OpenAI client ---
external_client = OpenAI(api_key=str(key), base_url=str(base_path))
model_name = None

# --- Streamlit App Styling ---
st.set_page_config(
    page_title="🤖 AI Content Creator",
    page_icon="📝",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for fonts, colors, hover and animations
st.markdown(
    """
    <style>
    /* Button styling with hover animation */
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        font-size: 18px;
        border-radius: 10px;
        padding: 10px 20px;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #45a049;  
        color: white;                
        transform: scale(1.1) rotate(-1deg); /* slight zoom & rotation */
        box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
    }

    /* Slider styling */
    .stSlider>div>div>div>div {
        color: #FF5733;
    }

    /* Text input animation on focus */
    .stTextInput>div>div>input:focus {
        border: 2px solid #1f77b4;
        box-shadow: 0 0 5px rgba(31,119,180,0.5);
        transition: all 0.3s ease-in-out;
    }

    /* Selectbox animation on hover */
    .stSelectbox>div>div>div>div:hover {
        transform: scale(1.02);
        transition: all 0.2s ease;
    }

    /* Markdown title animation */
    .stMarkdown h1 {
        color: #1f77b4;
        animation: fadeIn 1.5s ease-in-out;
    }

    /* Fade-in keyframes */
    @keyframes fadeIn {
        from {opacity: 0;}
        to {opacity: 1;}
    }

    /* Generated content box animation */
    .generated-content {
        background-color:#f0f8ff;
        padding:15px;
        border-radius:10px;
        font-size:16px;
        animation: slideIn 0.8s ease-out;
    }

    @keyframes slideIn {
        from {opacity:0; transform: translateY(20px);}
        to {opacity:1; transform: translateY(0);}
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- App Title ---
st.markdown("## 📝 Content Creation AI Agent")
st.markdown("Generate Blogs, Emails & Social Media Posts in seconds! 🚀")

# --- User Inputs ---
content_type = st.selectbox("📂 Select Content Type", ["Blog", "Email", "Social Media"])
topic = st.text_input("✏️ Enter Topic / Title", placeholder="E.g., Benefits of AI in Education")
tone = st.selectbox("🎭 Select Tone", ["Informative", "Emotional", "Humorous"])
word_count = st.slider("📏 Word Limit", 50, 500, 200)

# --- Generate Button ---
if st.button("🚀 Generate Content"):
    if not topic.strip():
        st.warning("⚠️ Please enter a topic or title before generating content!")
    else:
        key_type = content_type.lower()
        prompt = templates[key_type].format(title=topic, topic=topic, tone=tone, word_count=word_count)
        
        # Spinner with animation text
        with st.spinner("🤖 Generating content... Please wait!"):
            response = external_client.chat.completions.create(
                model="gemini-2.5-flash",
                messages=[{"role": "user", "content": prompt}]
            )

        # Show output with slide-in animation
        st.subheader("✨ Generated Content:")
        st.markdown(f"<div class='generated-content'>{response.choices[0].message.content}</div>", unsafe_allow_html=True)
