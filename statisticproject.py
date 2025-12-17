# survey_analysis_app.py
import streamlit as st
import pandas as pd

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Survey Data Analysis",
    layout="wide"
)

# =========================
# CUSTOM UI STYLE (ELEGANT, NO EMOJI, DEFAULT BACKGROUND)
# =========================
custom_css = """
<style>
    /* Headings */
    h1, h2, h3 {
        color: #FFC0D9; /* same soft pink as About the Creator */
        font-family: 'Poppins', 'Segoe UI', sans-serif;
        font-weight: 600;
        letter-spacing: 0.3px;
    }

    /* Body text */
    p, label, span, div {
        color: #F5F5F5;
        font-size: 15px;
        font-family: 'Segoe UI', 'Arial', sans-serif;
    }

    /* Sidebar title */
    .sidebar-title {
        color: #FFC0D9; /* soft pink */
        font-size: 20px;
        font-weight: 600;
    }

    /* Creator box */
    .creator-box {
        border-left: 4px solid #FF8FB1; /* pink accent */
        padding-left: 14px;
        margin-top: 12px;
        line-height: 1.7;
    }

    /* Section separators */
    hr {
        border: none;
        border-top: 1px solid #FFB6C1;
        margin: 20px 0;
    }

    /* Buttons */
    button[kind="primary"] {
        background-color: transparent;
        border: 1.5px solid #FF8FB1;
        color: #FFFFFF;
        border-radius: 8px;
        font-weight: 500;
    }

    button[kind="primary"]:hover {
        background-color: rgba(255, 143, 177, 0.15);
        border-color: #FFC0D9;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# =========================
# SIDEBAR - CREATOR PROFILE
# =========================
st.sidebar.markdown("<div class='sidebar-title'>About the Creator</div>", unsafe_allow_html=True)
st.sidebar.markdown(
    """
    <div class="creator-box">
    <b>Author</b><br>
    Zahira Putri Muqarrabin<br><br>
    <b>Instagram</b><br>
    @ziramqn<br><br>
    <b>Email</b><br>
    zahira.muqarrabin@student.president.ac.id
    </div>
    """,
    unsafe_allow_html=True
)

st.sidebar.markdown("---")

# =========================
# LANGUAGE SELECTION
# =========================
lang = st.sidebar.selectbox("Language / Bahasa", ["English", "Indonesia"])

text = {
    "English": {
        "title": "Survey Data Analysis Web Application",
        "desc": "This application analyzes numeric survey data using descriptive statistics and correlation analysis.",
        "upload_header": "Upload Survey Data",
        "upload_label": "Upload Excel file (.xlsx)",
        "success": "File uploaded successfully.",
        "preview": "Data Preview",
        "desc_stat": "Descriptive Statistics",
        "select_var": "Select numeric variables",
        "assoc": "Correlation Analysis",
        "var_x": "Variable X",
        "var_y": "Variable Y",
        "method": "Correlation Method",
        "run": "Run Analysis",
        "result": "Analysis Result",
        "coef": "Correlation Coefficient",
        "warning": "The dataset must contain at least two numeric variables.",
        "info": "Please upload an Excel file to begin the analysis.",
        "footer": "Developed for academic and survey data analysis purposes."
    },
    "Indonesia": {
        "title": "Aplikasi Analisis Data Survei",
        "desc": "Aplikasi ini digunakan untuk menganalisis data survei numerik menggunakan statistik deskriptif dan analisis korelasi.",
        "upload_header": "Unggah Data Survei",
        "upload_label": "Unggah file Excel (.xlsx)",
        "success": "File berhasil diunggah.",
        "preview": "Pratinjau Data",
        "desc_stat": "Statistik Deskriptif",
        "select_var": "Pilih variabel numerik",
        "assoc": "Analisis Korelasi",
        "var_x": "Variabel X",
        "var_y": "Variabel Y",
        "method": "Metode Korelasi",
        "run": "Jalankan Analisis",
        "result": "Hasil Analisis",
        "coef": "Koefisien Korelasi",
        "warning": "Dataset harus memiliki minimal dua variabel numerik.",
        "info": "Silakan unggah file Excel untuk memulai analisis.",
        "footer": "Dikembangkan untuk keperluan analisis data survei dan akademik."
    }
}

T = text[lang]

# =========================
# MAIN TITLE
# =========================
st.title(T["title"])
st.markdown(T["desc"])

# =========================
# FILE UPLOADER
# =========================
st.header(T["upload_header"])
file = st.file_uploader(T["upload_label"], type=["xlsx"])

if file:
    df = pd.read_excel(file)
    st.success(T["success"])

    # =========================
    # DATA PREVIEW
    # =========================
    st.subheader(T["preview"])
    st.dataframe(df)

    # =========================
    # NUMERIC COLUMNS (PANDAS ONLY)
    # =========================
    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    if len(numeric_cols) < 2:
        st.warning(T["warning"])
    else:
        # =========================
        # DESCRIPTIVE ANALYSIS
        # =========================
        st.header(T["desc_stat"])
        selected_desc = st.multiselect(
            T["select_var"],
            numeric_cols,
            default=numeric_cols
        )

        if selected_desc:
            desc_df = df[selected_desc].describe().T
            st.dataframe(desc_df)

        # =========================
        # CORRELATION ANALYSIS (PANDAS)
        # =========================
        st.header(T["assoc"])

        col1, col2 = st.columns(2)
        with col1:
            var_x = st.selectbox(T["var_x"], numeric_cols)
        with col2:
            var_y = st.selectbox(T["var_y"], numeric_cols, index=1)

        method = st.radio(T["method"], ["Pearson", "Spearman"], horizontal=True)

        if st.button(T["run"]):
            corr = df[var_x].corr(df[var_y], method=method.lower())

            st.subheader(T["result"])
            st.write(f"{T['coef']} ({method}): {corr:.4f}")

else:
    st.info(T["info"])

# =========================
# FOOTER
# =========================
st.markdown("---")
st.markdown(T["footer"])
