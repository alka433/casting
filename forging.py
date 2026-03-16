import streamlit as st

st.title("Intelligent Forging Process Selection Tool")

st.header("Enter Component Parameters")

# ---------------- USER INPUT ----------------

material = st.selectbox(
    "Material Type",
    ["Carbon Steel","Alloy Steel","Aluminum","Titanium","Copper Alloy"]
)

weight = st.number_input("Component Weight (kg)",0.1,300000.0)

length = st.number_input("Component Length (mm)",1.0)
width = st.number_input("Component Width (mm)",1.0)
height = st.number_input("Component Height (mm)",1.0)

complexity = st.selectbox(
    "Shape Complexity",
    ["Simple","Moderate","Complex"]
)

section_thickness = st.number_input("Minimum Section Thickness (mm)",1.0)

tolerance = st.number_input("Dimensional Tolerance (mm)",0.01)

surface_finish = st.number_input("Surface Finish (Ra µm)",0.5)

production_volume = st.number_input("Production Volume",1)

# ---------------- SELECTION LOGIC ----------------

# Die Type Selection
if complexity == "Simple" and production_volume < 1000 and weight > 100:
    die_type = "Open Die Forging"
else:
    die_type = "Closed Die Forging"

# Temperature Selection
if material in ["Carbon Steel","Alloy Steel","Titanium"]:
    forging_temp = "Hot Forging"
elif material == "Aluminum":
    forging_temp = "Warm Forging"
else:
    forging_temp = "Cold/Warm Forging"

# Equipment Selection
if weight > 200 or complexity == "Complex":
    equipment = "Press Forging"
else:
    equipment = "Hammer Forging"

# ---------------- OUTPUT ----------------

st.header("Recommended Forging Process")

st.write("**Selected Die Type:**", die_type)
st.write("**Recommended Temperature:**", forging_temp)
st.write("**Recommended Equipment:**", equipment)

# Additional Info
st.subheader("Component Summary")

st.write("Material:", material)
st.write("Weight:", weight,"kg")
st.write("Dimensions:",length,"x",width,"x",height,"mm")
st.write("Shape Complexity:",complexity)
st.write("Section Thickness:",section_thickness,"mm")
st.write("Tolerance:",tolerance,"mm")
st.write("Surface Finish:",surface_finish,"Ra µm")
st.write("Production Volume:",production_volume)