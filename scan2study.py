import streamlit as st
from PIL import Image, ImageEnhance, ImageFilter
from datetime import date

# ===============================
# PAGE TITLE
# ===============================
st.title("📚 Scan2Study - Enhance Your Notes")

# ===============================
# SIDEBAR - BACKGROUND & DATE
# ===============================
bg_choice = st.sidebar.selectbox(
    "🎨 Choose Background",
    ["White", "Dark", "Blue Gradient", "Red Galaxy", "Sunset", "Ocean"]
)

# Study date selector
selected_date = st.sidebar.date_input("📅 Study Date", date.today())

# Apply background styles
if bg_choice == "White":
    st.markdown("<style>.stApp {background-color:white; color:black;}</style>", unsafe_allow_html=True)
elif bg_choice == "Dark":
    st.markdown("<style>.stApp {background-color:#0e1117; color:white;}</style>", unsafe_allow_html=True)
elif bg_choice == "Blue Gradient":
    st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg,#89f7fe,#66a6ff); color:black; }
    </style>
    """, unsafe_allow_html=True)
elif bg_choice == "Red Galaxy":
    st.markdown("""
    <style>
    .stApp { 
        background: linear-gradient(135deg, #ff004c, #6a00ff, #000000);
        color:white;
    }
    </style>
    """, unsafe_allow_html=True)
elif bg_choice == "Sunset":
    st.markdown("""
    <style>
    .stApp { 
        background: linear-gradient(135deg, #ff7e5f, #feb47b);
        color:black;
    }
    </style>
    """, unsafe_allow_html=True)
elif bg_choice == "Ocean":
    st.markdown("""
    <style>
    .stApp { 
        background: linear-gradient(135deg, #00c6ff, #0072ff);
        color:white;
    }
    </style>
    """, unsafe_allow_html=True)

# ===============================
# SESSION STATE FOR HISTORY
# ===============================
if "scans" not in st.session_state:
    st.session_state.scans = []

# ===============================
# USER INPUT - IMAGE UPLOAD
# ===============================
uploaded_file = st.file_uploader("Upload your handwritten notes", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    st.subheader("Original Image")
    st.image(image, use_container_width=True)

    # ===============================
    # ENHANCE IMAGE
    # ===============================
    gray = image.convert("L")
    sharp = gray.filter(ImageFilter.SHARPEN)
    enhancer = ImageEnhance.Contrast(sharp)
    enhanced = enhancer.enhance(2.5)

    st.subheader("Enhanced Image")
    st.image(enhanced, use_container_width=True)

    # ===============================
    # SAVE ENHANCED SCAN
    # ===============================
    if st.button("💾 Save Scan to History"):
        st.session_state.scans.append({
            "original": image,
            "enhanced": enhanced,
            "filename": uploaded_file.name,
            "date": str(selected_date)
        })
        st.success("Scan saved!")

# ===============================
# VIEW SCAN HISTORY
# ===============================
if st.session_state.scans:
    st.subheader("📂 Scan History")
    for idx, scan in enumerate(st.session_state.scans):
        st.write(f"**{scan['filename']}** - {scan['date']}")
        col1, col2 = st.columns(2)
        with col1:
            st.image(scan["original"], caption="Original", use_container_width=True)
        with col2:
            st.image(scan["enhanced"], caption="Enhanced", use_container_width=True)
        st.markdown("---")