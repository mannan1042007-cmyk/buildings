"""
CivilXpert AI Pro
Developer: Abdul Mannan

This is the project scaffold (Part 1). It includes a professional UI,
navigation, and placeholders for engineering modules.
"""

import streamlit as st
import plotly.graph_objects as go

st.set_page_config(
    page_title="CivilXpert AI Pro",
    page_icon="🏗️",
    layout="wide"
)

st.markdown("""
<style>
.stApp{
background:linear-gradient(135deg,#0f172a,#1e3a8a,#0ea5e9);
background-attachment:fixed;
}
.glass{
background:rgba(255,255,255,.08);
padding:20px;
border-radius:18px;
border:1px solid rgba(255,255,255,.2);
backdrop-filter:blur(10px);
color:white;
}
.metric{
padding:15px;
border-radius:15px;
background:rgba(255,255,255,.08);
text-align:center;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🏗️ CivilXpert AI Pro")
page = st.sidebar.radio(
    "Modules",
    [
        "Dashboard",
        "Building Advisor",
        "Soil Analysis",
        "Concrete Mix",
        "Material Estimator",
        "Cost Estimator",
        "Report"
    ]
)

st.title("🏗️ CivilXpert AI Pro")
st.caption("Developed by Abdul Mannan")

if page == "Dashboard":
    c1,c2,c3,c4 = st.columns(4)
    for c,t,v in zip(
        [c1,c2,c3,c4],
        ["Modules","Concrete Grades","Foundation Types","Reports"],
        [7,9,5,"PDF"]
    ):
        with c:
            st.markdown(f"<div class='metric'><h3>{t}</h3><h2>{v}</h2></div>", unsafe_allow_html=True)

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=82,
        title={"text":"Project Completion"},
        gauge={"axis":{"range":[0,100]}}
    ))
    st.plotly_chart(fig, use_container_width=True)

elif page == "Building Advisor":
    st.header("Building Recommendation")
    soil = st.selectbox("Soil Type",[
        "Clay","Sand","Gravel","Rock","Silt","Peat","Black Cotton Soil"
    ])
    floors = st.slider("Number of Floors",1,10,2)
    plot = st.number_input("Plot Area (m²)",50,5000,250)

    if st.button("Generate Recommendation"):
        if soil in ["Rock","Gravel"]:
            foundation="Isolated Footing"
            concrete="M25"
        elif soil=="Clay":
            foundation="Raft Foundation"
            concrete="M30"
        else:
            foundation="Pile Foundation"
            concrete="M30"

        st.success("Preliminary Recommendation")
        st.write(f"**Foundation:** {foundation}")
        st.write(f"**Suggested Concrete:** {concrete}")
        st.write(f"**Maximum Floors (preliminary):** {min(floors+1,5)}")
        st.info("These are preliminary recommendations only and must be verified by a licensed structural engineer.")

elif page == "Soil Analysis":
    st.header("Soil Analysis")
    st.info("Detailed soil analysis module will be added in the next version.")

elif page == "Concrete Mix":
    st.header("Concrete Mix Calculator")
    grade=st.selectbox("Concrete Grade",["M5","M10","M15","M20","M25","M30","M35","M40"])
    volume=st.number_input("Concrete Volume (m³)",0.1,1000.0,1.0)
    if st.button("Estimate Mix"):
        st.write(f"Grade: {grade}")
        st.write(f"Volume: {volume:.2f} m³")
        st.write("Detailed cement, sand, aggregate and water calculations will be expanded in later versions.")

elif page == "Material Estimator":
    st.header("Material Estimator")
    st.write("Coming soon.")

elif page == "Cost Estimator":
    st.header("Cost Estimator")
    st.write("Coming soon.")

else:
    st.header("PDF Report")
    st.write("PDF generation module will be added.")

st.markdown("---")
st.caption("© CivilXpert AI Pro | Abdul Mannan")

