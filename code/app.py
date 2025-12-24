import streamlit as st
import pandas as pd
import numpy as np
import joblib
import matplotlib.pyplot as plt

# Load Models
scaler = joblib.load('scaler.pkl')
model = joblib.load('kmeans_model.pkl')

# Feature names
features = [
    'Revenue', 'ProfitMargin', 'MarketCap', 'GrowthRate',
    'ESG_Overall', 'CarbonEmissions', 'WaterUsage', 'EnergyConsumption'
]

# Cluster labels
cluster_labels = {
    0: ("🔵 นักเก็งกำไร", "เติบโตดี แต่พลังงานสูง ESG กลางๆ "
    "บริษัทในกลุ่มนี้มีแนวโน้มเติบโตทางการเงินที่สูงอย่างรวดเร็ว และอาจมีรายได้หรือผลกำไรที่เพิ่มขึ้นในระยะสั้น "
    "แต่สิ่งที่ควรระวังคือระดับการใช้พลังงานและทรัพยากรธรรมชาติที่สูง "
    "ส่งผลต่อภาพลักษณ์ด้านความยั่งยืน (ESG) ที่อยู่ในระดับกลางหรือต่ำ "
    "บริษัทเหล่านี้มักดึงดูดนักลงทุนที่เน้นกำไรในระยะสั้นมากกว่าการลงทุนระยะยาวหรือการพัฒนาอย่างยั่งยืน"),
    1: ("🟡 เสี่ยงต่ำแต่ไม่ยั่งยืน", "กำไรกลางๆ ESG ต่ำ "
    "กลุ่มนี้ประกอบด้วยบริษัทที่มีความมั่นคงทางการเงินในระดับหนึ่ง "
    "และมีความเสี่ยงต่ำในเชิงเศรษฐกิจ แต่กลับไม่ค่อยให้ความสำคัญกับการพัฒนาอย่างยั่งยืน "
    "เช่น การควบคุมคาร์บอนหรือการใช้ทรัพยากรอย่างมีประสิทธิภาพ ค่า ESG อยู่ในระดับค่อนข้างต่ำ "
    "นักลงทุนที่มองหาความมั่นคงอาจสนใจกลุ่มนี้ "
    "แต่ควรพิจารณาความเสี่ยงในด้านสิ่งแวดล้อมและภาพลักษณ์องค์กรในระยะยาว"),
    2: ("🟢 ดาวรุ่งยั่งยืน", "เติบโตน้อย แต่ยั่งยืนมาก ESG สูง "
    "บริษัทในกลุ่มนี้อาจไม่ได้มีการเติบโตทางการเงินที่โดดเด่นหรือรวดเร็ว แต่มีจุดแข็งด้านความยั่งยืน (ESG) ที่สูงมาก เช่น การปล่อยคาร์บอนต่ำ การใช้น้ำและพลังงานอย่างมีประสิทธิภาพ และมีภาพลักษณ์ที่ดีในเรื่องความรับผิดชอบต่อสังคม "
    "เหมาะสำหรับนักลงทุนที่สนใจการลงทุนอย่างมีจริยธรรมหรือเน้นระยะยาว "
    "แม้ผลตอบแทนจะไม่ได้หวือหวาในระยะสั้น"),
    3: ("🟠 ครบเครื่องน่าลงทุน", "เติบโตสูง ESG สูง แม้ปล่อยพลังงานมาก "
    "กลุ่มนี้เป็นบริษัทที่มีทั้งการเติบโตทางธุรกิจที่ชัดเจน และให้ความสำคัญกับการพัฒนาอย่างยั่งยืนในระดับสูง แม้ว่าอาจมีการปล่อยพลังงานหรือคาร์บอนมากในบางมิติ แต่โดยรวมยังสามารถรักษาสมดุลได้ดีระหว่างผลประกอบการและความรับผิดชอบต่อสังคม "
    "บริษัทในกลุ่มนี้จึงเหมาะกับนักลงทุนที่ต้องการผลตอบแทนระยะยาวควบคู่กับการลงทุนที่มีคุณค่าและภาพลักษณ์ดี") 
}

# THEME HACK
st.set_page_config(page_title="Clustering App", page_icon="📊", layout="centered")
st.markdown("""
    <style>
    .stApp { background-color: #fafafa; font-family: 'Kanit', sans-serif; }
    .stTextInput > div > input {
        background-color: 
#f7f0f0
;
        border: 1px solid #ccc;
        border-radius: 6px;
        padding: 8px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
    }
    .stTextInput > div > input:focus {
        outline: none;
        border: 1px solid #007acc;
        box-shadow: 0 0 8px rgba(0,122,204,0.3);
    }
    </style>
""", unsafe_allow_html=True)

# INITIAL SESSION STATE
if "submitted" not in st.session_state:
    st.session_state.submitted = False
if "input_data" not in st.session_state:
    st.session_state.input_data = {}

# PAGE 1: INPUT FORM

# ฟังก์ชัน callback เพื่อจัดการลบเลข 0 นำหน้า input
def on_input_change(key):
    val = st.session_state[key]
    if val == '':
        st.session_state[key] = '0'
    else:
        new_val = val.lstrip('0')
        if new_val == '':
            new_val = '0'
        st.session_state[key] = new_val

if not st.session_state.submitted:
    st.title("📊 จัดกลุ่มบริษัทเพื่อการลงทุน")
    st.markdown("กรอกข้อมูลด้านล่าง (ถ้าไม่มีข้อมูลให้คง 0 ไว้)") 
    st.markdown("สำหรับคะแนน ESG โดยรวม (ESG_Overall) ให้กรอกคะแนนช่วง 0-100 คะแนนเท่านั้น")

    with st.form("input_form"):
        user_input = {}
        for f in features:
            key = f"_input_{f}"
            if key not in st.session_state:
                st.session_state[key] = '0'
            st.text_input(f"{f}:", key=key)
        submitted = st.form_submit_button("✅ ประเมินกลุ่ม")

        
    if submitted:
        try:
            input_values = []
            for f in features:
                val = st.session_state[f"_input_{f}"].lstrip('0') or '0'
                input_values.append(float(val))
            st.session_state.input_data = input_values
            st.session_state.submitted = True
            st.toast("✅ ข้อมูลถูกส่งเรียบร้อย!", icon="🎉")
            st.experimental_rerun()
        except ValueError:
            st.error("⚠️ กรุณากรอกเฉพาะตัวเลขเท่านั้น") 



# PAGE 2: RESULT PAGE
else:
    st.title("🎯 ผลการจัดกลุ่มบริษัทของคุณ")

    try:
        input_df = pd.DataFrame([st.session_state.input_data], columns=features)
        input_scaled = scaler.transform(input_df)
        cluster = model.predict(input_scaled)[0]
        label, desc = cluster_labels.get(cluster, ("ไม่รู้จักกลุ่ม", "ไม่พบข้อมูล"))

        st.success(f"กลุ่มที่คุณอยู่คือ: **{label}**", icon="📌")
        st.info(f"🔍 คำอธิบาย: {desc}")
        st.write("📊 ข้อมูลของคุณ:", input_df.T)


        if st.button("🔄 ประเมินใหม่"):
            st.session_state.submitted = False
            st.session_state.input_data = {}
            st.experimental_rerun()

    except Exception as e:
        st.error(f"เกิดข้อผิดพลาดในการประมวลผล: {e}")
