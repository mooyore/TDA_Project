# 📊 การจัดกลุ่มบริษัทพลังงานตาม ESG เพื่อช่วยตัดสินใจลงทุน

**Clustering Energy Companies by ESG Performance for Investment Insight**
โปรเจกต์ Specialized Track CP2025 (TDA2025)

โปรเจกต์นี้จัดกลุ่มบริษัทในอุตสาหกรรมพลังงานด้วย **K-Means Clustering** จากคะแนน ESG ตัวชี้วัดทางการเงิน และการใช้ทรัพยากรสิ่งแวดล้อม เพื่อดูว่าแต่ละกลุ่มเหมาะกับนักลงทุนแบบไหน ในโปรเจกต์มีทั้ง notebook วิเคราะห์ข้อมูล, dashboard ใน Power BI และเว็บแอป **Streamlit** ที่ผู้ใช้กรอกข้อมูลบริษัทแล้วรู้ได้ทันทีว่าบริษัทนั้นอยู่กลุ่มไหน

---

## 🎯 โจทย์ (Problem Statement)

> จากข้อมูลบริษัทพลังงานช่วงปี 2015–2025 เราจัดกลุ่มบริษัทตามระดับ ESG และปัจจัยทางการเงิน (เช่น Profit Margin, Revenue, Growth Rate) รวมถึงการใช้ทรัพยากรสิ่งแวดล้อม เพื่อหากลุ่มบริษัทที่มีลักษณะเด่นสำหรับการลงทุนได้หรือไม่?

| SMART | รายละเอียด |
|---|---|
| **Specific** | ศึกษาเฉพาะบริษัทในอุตสาหกรรมพลังงาน โดยใช้ข้อมูล ESG และตัวชี้วัดทางการเงิน |
| **Measurable** | ESG Score, Profit Margin, Carbon Emissions, Revenue, Market Cap, Water Usage ฯลฯ |
| **Achievable** | ใช้ชุดข้อมูลจาก Kaggle ที่มีทั้งข้อมูล ESG และผลประกอบการ |
| **Relevant** | ช่วยประกอบการตัดสินใจของนักลงทุนด้านพลังงาน |
| **Time-bound** | ข้อมูลปี 2015 – 2025 |

---

## 📁 โครงสร้างโปรเจกต์

```
TDA_Project/
├── code/
│   ├── Project_TDA2025.ipynb       # Notebook: EDA → Preprocessing → Modeling → Evaluation
│   └── app.py                      # เว็บแอป Streamlit สำหรับทำนายกลุ่มบริษัท
├── data/
│   └── company_esg_financial_dataset.csv   # ชุดข้อมูลต้นฉบับ (11,000 แถว)
├── model.pkl/                      # โฟลเดอร์เก็บโมเดลที่เทรนแล้ว
│   ├── scaler.pkl                  # MinMaxScaler
│   └── kmeans_model.pkl            # KMeans (k = 4)
├── powerBI/
│   ├── ESG_BI.pbix                 # ไฟล์ dashboard ของ Power BI
│   └── ESG_BI.pdf                  # dashboard ที่ export เป็น PDF
├── Project_TDA2025_Presentation.pdf  # สไลด์นำเสนอโปรเจกต์
└── link.txt                        # URL ตอนรันแอป Streamlit บนเครื่อง
```

---

## 🗂️ ชุดข้อมูล (Dataset)

- **แหล่งที่มา:** [ESG and Financial Performance Dataset – Kaggle](https://www.kaggle.com/datasets/shriyashjagtap/esg-and-financial-performance-dataset)
- **ขนาด:** 11,000 แถว × 16 คอลัมน์ (บริษัทสังเคราะห์ 1,000 แห่ง ใน 9 อุตสาหกรรม ปี 2015–2025)
- **ข้อมูลที่ใช้วิเคราะห์:** เฉพาะ `Industry == "Energy"` จำนวน 1,188 แถว

| คอลัมน์ | ความหมาย |
|---|---|
| `CompanyID`, `CompanyName` | รหัสและชื่อบริษัท (สังเคราะห์) |
| `Industry`, `Region`, `Year` | อุตสาหกรรม, ภูมิภาค, ปีที่รายงาน |
| `Revenue` | รายได้ต่อปี (ล้าน USD) |
| `ProfitMargin` | อัตรากำไรสุทธิ (%) |
| `MarketCap` | มูลค่าหลักทรัพย์ตามราคาตลาด (ล้าน USD) |
| `GrowthRate` | อัตราการเติบโตของรายได้เทียบปีก่อน (%) — ปี 2015 ไม่มีข้อมูล |
| `ESG_Overall` | คะแนน ESG รวม (0–100) |
| `ESG_Environmental`, `ESG_Social`, `ESG_Governance` | คะแนน ESG แยกด้าน (0–100) |
| `CarbonEmissions` | การปล่อยคาร์บอนต่อปี (ตัน CO₂) |
| `WaterUsage` | การใช้น้ำต่อปี (ลูกบาศก์เมตร) |
| `EnergyConsumption` | การใช้พลังงานต่อปี (MWh) |

---

## 🔄 ขั้นตอนการทำงาน (CRISP-DM)

1. **Business Understanding** – ตั้งโจทย์และ SMART Goal
2. **Data Understanding / EDA**
   - ตรวจหาค่า Null: `GrowthRate` ว่าง 1,000 แถว (ข้อมูลปี 2015)
   - เปรียบเทียบ Profit Margin, Market Cap, ESG และการใช้ทรัพยากรของแต่ละอุตสาหกรรม → อุตสาหกรรมพลังงานใช้พลังงานรวมมากที่สุด และมี Market Cap สูงเป็นอันดับ 2 รองจาก Technology
   - ดูการกระจายของ ESG / Profit Margin ในกลุ่มพลังงาน (ESG เฉลี่ยประมาณ 49, Profit Margin เฉลี่ยประมาณ 10.5%)
   - ทำ Correlation และ OLS Regression ระหว่าง `ESG_Overall` กับ `ProfitMargin` → R² ≈ 0.015 แปลว่า ESG อย่างเดียวอธิบายกำไรได้น้อยมาก จึงต้องใช้หลายตัวแปรร่วมกัน
3. **Data Preparation**
   - กรองเฉพาะอุตสาหกรรม Energy
   - เติมค่า Null ใน `GrowthRate` ด้วยค่าเฉลี่ยของกลุ่มพลังงาน (≈ 2.19)
   - ลบคอลัมน์ `CompanyID`, `CompanyName`, `Region`
   - ปรับสเกลข้อมูลด้วย **MinMaxScaler**
4. **Modeling** – **K-Means** โดยใช้ 8 features:
   `Revenue`, `ProfitMargin`, `MarketCap`, `GrowthRate`, `ESG_Overall`, `CarbonEmissions`, `WaterUsage`, `EnergyConsumption`
5. **Evaluation**
   - **Elbow Method** → k = 4
   - **Calinski-Harabasz Index** → k = 4 (ตรงกับ Elbow)
   - **Silhouette Score** → สูงสุดที่ k = 3 แต่ผลแบบ k = 4 ตีความเชิงธุรกิจได้ดีกว่า จึงเลือก **k = 4**
   - แสดงผลการจัดกลุ่มเป็น 2 มิติด้วย PCA
6. **Deployment** – เว็บแอป Streamlit + Dashboard Power BI

---

## 🧩 ผลการจัดกลุ่ม (4 Clusters)

| Cluster | ชื่อกลุ่ม | ลักษณะ | เหมาะกับนักลงทุนแบบ |
|:---:|---|---|---|
| 0 | 🔵 **นักเก็งกำไร** | เติบโตดี แต่ใช้พลังงานสูง ESG ปานกลาง | เน้นกำไรระยะสั้น |
| 1 | 🟡 **เสี่ยงต่ำแต่ไม่ยั่งยืน** | กำไรปานกลาง การเงินมั่นคง แต่ ESG ต่ำ | เน้นความมั่นคง (แต่ต้องระวังความเสี่ยงด้านสิ่งแวดล้อม) |
| 2 | 🟢 **ดาวรุ่งยั่งยืน** | เติบโตน้อย แต่ ESG สูง ใช้ทรัพยากรอย่างมีประสิทธิภาพ | ลงทุนอย่างมีจริยธรรม / ระยะยาว |
| 3 | 🟠 **ครบเครื่องน่าลงทุน** | เติบโตสูง ESG สูง แม้ใช้พลังงานมาก | ต้องการผลตอบแทนระยะยาวควบคู่ภาพลักษณ์ที่ดี |

> ชื่อกลุ่มและคำอธิบายด้านบนตรงกับที่ใช้ใน `code/app.py`

---

## 🚀 วิธีรันโปรเจกต์

### 1. ติดตั้ง

แนะนำ **Python 3.11** เพราะโมเดลถูกบันทึกด้วย `scikit-learn 1.2.2` ถ้าใช้เวอร์ชันอื่น อาจโหลดไฟล์ `.pkl` ไม่ได้หรือมีคำเตือนขึ้น

```bash
git clone https://github.com/mooyore/TDA_Project.git
cd TDA_Project

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install "scikit-learn==1.2.2" "streamlit<1.37" pandas numpy joblib matplotlib seaborn statsmodels jupyter
```

> `app.py` เรียกใช้ `st.experimental_rerun()` ซึ่งถูกถอดออกใน Streamlit เวอร์ชันใหม่ จึงต้องใช้เวอร์ชันต่ำกว่า 1.37 (หรือแก้โค้ดเป็น `st.rerun()` ก่อนใช้เวอร์ชันใหม่)

### 2. รันเว็บแอป Streamlit

`app.py` โหลด `scaler.pkl` และ `kmeans_model.pkl` จาก **โฟลเดอร์ที่รันคำสั่ง** จึงต้องเข้าไปรันในโฟลเดอร์ `model.pkl/`

```bash
cd model.pkl
streamlit run ../code/app.py
```

แล้วเปิดเบราว์เซอร์ที่ http://localhost:8501

**วิธีใช้งาน**
1. กรอกค่าทั้ง 8 ตัว ได้แก่ Revenue, ProfitMargin, MarketCap, GrowthRate, ESG_Overall (0–100), CarbonEmissions, WaterUsage, EnergyConsumption (ถ้าไม่มีข้อมูล ให้ปล่อยเป็น 0)
2. กด **✅ ประเมินกลุ่ม**
3. แอปจะแสดงว่าบริษัทอยู่กลุ่มไหน พร้อมคำอธิบาย กด **🔄 ประเมินใหม่** เพื่อกรอกข้อมูลใหม่

### 3. เปิด Notebook

```bash
jupyter notebook code/Project_TDA2025.ipynb
```

> ใน notebook มีพาธอ่านไฟล์ CSV ที่ชี้ไปยังเครื่องของผู้พัฒนา ก่อนรันให้แก้เป็น
> ```python
> data = pd.read_csv('../data/company_esg_financial_dataset.csv')
> ```

### 4. Dashboard Power BI

เปิดไฟล์ `powerBI/ESG_BI.pbix` ด้วย [Power BI Desktop](https://www.microsoft.com/power-platform/products/power-bi/desktop) หรือดูภาพรวมได้จาก `powerBI/ESG_BI.pdf` ในไฟล์มีกราฟดังนี้
- Profit Margin แยกตามอุตสาหกรรม
- Market Cap แยกตามอุตสาหกรรม
- การใช้น้ำ / พลังงาน / การปล่อยคาร์บอน แยกตามอุตสาหกรรม
- ESG Overall แยกตามอุตสาหกรรม
- Growth Rate ของอุตสาหกรรมพลังงานในแต่ละปี

---

## 🛠️ เครื่องมือที่ใช้

- **Python** – pandas, numpy, matplotlib, seaborn, statsmodels, scikit-learn, joblib
- **Streamlit** – เว็บแอปสำหรับทำนายกลุ่ม
- **Power BI** – Dashboard สรุปข้อมูล
- **Jupyter Notebook** – วิเคราะห์ข้อมูลและเทรนโมเดล

---

## ⚠️ ข้อจำกัด

- ชุดข้อมูลเป็น **ข้อมูลสังเคราะห์ (synthetic)** ผลลัพธ์จึงเหมาะกับการศึกษาเท่านั้น ไม่ควรใช้เป็นคำแนะนำการลงทุนจริง
- Cluster 3 มีสมาชิกเพียง 26 แถว (กลุ่มบริษัทรายได้และ Market Cap สูงมาก) จึงอาจได้รับผลจาก outlier
- ค่าที่กรอกในแอปควรอยู่ในหน่วยและช่วงเดียวกับชุดข้อมูลต้นฉบับ เพราะ MinMaxScaler เรียนรู้ช่วงค่าจากข้อมูลชุดนั้น

---

## 📑 เอกสารเพิ่มเติม

- สไลด์นำเสนอ: [`Project_TDA2025_Presentation.pdf`](Project_TDA2025_Presentation.pdf)
- Dashboard: [`powerBI/ESG_BI.pdf`](powerBI/ESG_BI.pdf)
