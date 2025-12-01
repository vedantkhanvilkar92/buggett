import streamlit as st
import pandas as pd

# ------------------ PAGE CONFIG ------------------
st.set_page_config(
    page_title="Budget Data Dashboard",
    page_icon="📊",
    layout="wide"
)

# ------------------ CUSTOM CSS ------------------
st.markdown("""
<style>
    .main-title {
        font-size: 42px;
        font-weight: 700;
        color: #2C3E50;
        margin-bottom: 10px;
    }
    .sub-header {
        font-size: 20px;
        font-weight: 600;
        margin-top: 20px;
        color: #34495E;
    }
    .card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }
    .upload-box {
        border: 2px dashed #3498DB !important;
        padding: 20px;
        border-radius: 12px;
        background-color: #ECF5FF;
    }
</style>
""", unsafe_allow_html=True)

# ------------------ TITLE ------------------
st.markdown("<div class='main-title'>📊 Budget 2014–2025 Dashboard</div>", unsafe_allow_html=True)
st.write("Upload your CSV to explore data insights with a clean, professional interface.")

# ------------------ SIDEBAR ------------------
with st.sidebar:
    st.header("📁 Upload CSV File")
    uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])
    st.markdown("---")
    st.write("**Tips:**")
    st.write("• Ensure the file is properly formatted.")
    st.write("• Numeric columns allow chart plotting.")
    st.write("• Supports large datasets smoothly.")

# ------------------ MAIN CONTENT ------------------
if uploaded_file is not None:
    
    df = pd.read_csv(uploaded_file)

    # ---- Raw Data Card ----
    st.markdown("<div class='sub-header'>📄 Raw Data</div>", unsafe_allow_html=True)
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.dataframe(df, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # ---- Summary Statistics Card ----
    st.markdown("<div class='sub-header'>📊 Summary Statistics</div>", unsafe_allow_html=True)
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.write(df.describe(include='all'))
    st.markdown("</div>", unsafe_allow_html=True)

    # ---- Chart Section ----
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    
    if len(numeric_cols) > 0:
        st.markdown("<div class='sub-header'>📈 Data Visualization</div>", unsafe_allow_html=True)
        st.markdown("<div class='card'>", unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            selected_col = st.selectbox("Select a numeric column to visualize", numeric_cols)

        with col2:
            chart_type = st.selectbox("Choose chart type", ["Line Chart", "Bar Chart", "Area Chart"])

        if chart_type == "Line Chart":
            st.line_chart(df[selected_col])
        elif chart_type == "Bar Chart":
            st.bar_chart(df[selected_col])
        else:
            st.area_chart(df[selected_col])

        st.markdown("</div>", unsafe_allow_html=True)

    else:
        st.warning("No numeric columns found for visualization.")

else:
    st.info("Please upload your CSV file from the sidebar to begin.")
