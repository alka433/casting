import streamlit as st
import pandas as pd

st.title("Intelligent Casting Process Selection Tool")

# ---------------- USER PRIORITY WEIGHTS ----------------

st.header("User Priority Weights")

w_mech = st.slider("Mechanical Properties Weight",0.0,1.0,0.20)
w_defect = st.slider("Defect Tolerance Weight",0.0,1.0,0.15)
w_lead = st.slider("Lead Time Weight",0.0,1.0,0.10)
w_draft = st.slider("Draft Angle Weight",0.0,1.0,0.05)
w_cavity = st.slider("Internal Cavity Weight",0.0,1.0,0.05)
w_shape = st.slider("Shape Complexity Weight",0.0,1.0,0.10)
w_size = st.slider("Part Size Weight",0.0,1.0,0.05)

w_weight = st.slider("Component Weight Importance",0.0,1.0,0.10)
w_tol = st.slider("Dimensional Tolerance Importance",0.0,1.0,0.10)
w_surface = st.slider("Surface Finish Importance",0.0,1.0,0.05)
w_volume = st.slider("Production Volume Importance",0.0,1.0,0.05)

# ---------------- COMPONENT REQUIREMENTS ----------------

st.header("Component Requirements")

material = st.selectbox(
"Material Type",
[
"Cast Iron","Carbon Steel","Alloy Steel",
"Aluminum Alloy","Magnesium Alloy",
"Copper Alloy","Zinc Alloy","Titanium Alloy"
]
)

component_type = st.selectbox(
"Component Type",
[
"General Mechanical Component",
"Pipe / Ring / Bushing",
"Billet / Slab / Rod"
]
)

shape_complexity = st.selectbox(
"Shape Complexity",
["Simple","Moderate","Complex"]
)

part_size = st.selectbox(
"Part Size",
["Small","Medium","Large"]
)

cavity = st.selectbox(
"Internal Cavity",
["Yes","No"]
)

draft_input = st.number_input("Required Draft Angle (degree)",0.0,5.0,1.0)

lead_input = st.number_input("Required Lead Time (weeks)",1,10,3)

component_weight = st.number_input("Component Weight (kg)",0.01,100000.0,10.0)

tolerance_req = st.number_input("Required Dimensional Tolerance (mm)",0.01,10.0,1.0)

surface_finish_req = st.number_input("Required Surface Finish (Ra µm)",0.1,50.0,6.0)

production_volume = st.number_input("Production Volume (parts/year)",1,5000000,1000)

# ---------------- PROCESS LIST ----------------

processes = [
"Sand Casting",
"Shell Moulding",
"Investment Casting",
"Gravity Die Casting",
"Pressure Die Casting",
"Lost Foam Casting",
"Centrifugal Casting",
"Continuous Casting"
]

# ---------------- MATERIAL MATRIX ----------------

material_matrix = {

"Cast Iron":[5,4.5,3.5,3,0.5,4,4,4.5],
"Carbon Steel":[4.5,4,4,2.5,0.5,3.5,3.5,4.5],
"Alloy Steel":[4,3.5,4.5,2,0.5,3,3.5,4],
"Aluminum Alloy":[4,3.5,4.5,4.5,5,4,3,2.5],
"Magnesium Alloy":[3,2.5,3.5,4,5,3,2,1.5],
"Copper Alloy":[4,3.5,4,3.5,3,3.5,4,2.5],
"Zinc Alloy":[2.5,2.5,3.5,4,5,2.5,1.5,1],
"Titanium Alloy":[2,1.5,5,1,0.5,1.5,1,0.5]

}

# ---------------- SHAPE MATRIX ----------------

shape_matrix = {

"Simple":[3.5,3.5,3,4,4.5,3.5,4,3],
"Moderate":[4,4,4,3.5,4,4,2.5,2],
"Complex":[4.5,4.5,5,3,3.5,4.5,1,0.5]

}

# ---------------- SIZE MATRIX ----------------

size_matrix = {

"Small":[3.5,4,4.5,3.5,4.5,4,2,1],
"Medium":[4,4,4,4,4,4,3,2.5],
"Large":[5,3.5,2.5,3.5,3,4.5,4,5]

}

# ---------------- OTHER PROCESS DATA ----------------

cavity_yes=[5,4.5,5,4,4,4.5,1,0.5]

cavity_no=[4,4,3.5,4,4,3.5,4.5,5]

draft_cap=[2,1,0.5,1.5,1,0,0,0]

defect_score=[3,4,4.5,4,3.5,3.5,4.5,4]

mech_score=[3,3.5,4,4,3.5,3.5,5,4.5]

lead_time=[1,0.75,2,1.5,3,1.5,1,0.5]

# ---------------- NEW ENGINEERING MATRICES ----------------

weight_range=[
(0.5,50000),
(0.1,200),
(0.01,100),
(0.5,300),
(0.01,50),
(0.5,10000),
(5,5000),
(500,100000)
]

tol_range=[
(1.5,6),
(0.5,2),
(0.05,0.5),
(0.2,1),
(0.02,0.2),
(0.5,3),
(0.5,2),
(5,10)
]

surface_finish=[12,6,2,4,1,8,6,25]

volume_range=[
(1,50000),
(100,100000),
(50,50000),
(500,100000),
(5000,1000000),
(100,20000),
(10,10000),
(1000,5000000)
]

# ---------------- CALCULATION ----------------

if st.button("Suggest Best Casting Process"):

    scores=[]

    for i in range(len(processes)):

        score=0

        score += material_matrix[material][i] * 0.20

        score += shape_matrix[shape_complexity][i] * w_shape

        score += size_matrix[part_size][i] * w_size

        if cavity=="Yes":
            score += cavity_yes[i] * w_cavity
        else:
            score += cavity_no[i] * w_cavity

        draft_diff = abs(draft_input - draft_cap[i])
        draft_score = max(0,5-draft_diff*2)
        score += draft_score * w_draft

        score += defect_score[i] * w_defect

        score += mech_score[i] * w_mech

        lead_diff = abs(lead_input-lead_time[i])
        lead_score = max(0,5-lead_diff)
        score += lead_score * w_lead

        # -------- Component Weight --------

        w_min,w_max = weight_range[i]

        if component_weight>=w_min and component_weight<=w_max:
            weight_score=5
        else:
            weight_score=1

        score += weight_score * w_weight

        # -------- Tolerance --------

        t_min,t_max = tol_range[i]

        if tolerance_req>=t_min and tolerance_req<=t_max:
            tol_score=5
        elif tolerance_req<t_min:
            tol_score=3
        else:
            tol_score=1

        score += tol_score * w_tol

        # -------- Surface Finish --------

        sf_diff = abs(surface_finish_req - surface_finish[i])
        sf_score = max(0,5-sf_diff*0.3)

        score += sf_score * w_surface

        # -------- Production Volume --------

        v_min,v_max = volume_range[i]

        if production_volume>=v_min and production_volume<=v_max:
            vol_score=5
        else:
            vol_score=2

        score += vol_score * w_volume

        # -------- Process Suitability --------

        if component_type=="Pipe / Ring / Bushing":

            if processes[i]=="Centrifugal Casting":
                score *=1.5
            else:
                score *=0.5

        elif component_type=="Billet / Slab / Rod":

            if processes[i]=="Continuous Casting":
                score *=1.7
            else:
                score *=0.5

        scores.append(score)

    result=pd.DataFrame({
        "Casting Process":processes,
        "Score":scores
    })

    result=result.sort_values(by="Score",ascending=False)

    st.subheader("Ranking of Casting Processes")

    st.dataframe(result)

    st.success("Best Process : "+result.iloc[0]["Casting Process"])