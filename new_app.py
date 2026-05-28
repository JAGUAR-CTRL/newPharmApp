import streamlit as st
import time

# --- SYSTEM PAGE CONFIGURATION ---
st.set_page_config(
    page_title="PharmXpert EMR - Enterprise Workspace",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- ENTERPRISE CLASS BRANDING & CSS STYLES ---
st.markdown("""
    <style>
        .main-header {
            background: linear-gradient(135deg, #1e3a8a 0%, #0f172a 100%);
            padding: 30px;
            border-radius: 8px;
            color: #ffffff;
            margin-bottom: 25px;
        }
        .main-header h1 { margin: 0; font-size: 28pt; font-weight: 700; color: #ffffff !important; }
        .main-header p { margin: 5px 0 0 0; color: #93c5fd; font-size: 12pt; }
        .entity-card {
            background-color: #ffffff;
            padding: 18px;
            border-radius: 8px;
            border-top: 4px solid #2563eb;
            box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05);
            margin-bottom: 15px;
        }
        .allergy-alert-card {
            background-color: #fef2f2;
            padding: 20px;
            border-left: 6px solid #dc2626;
            border-radius: 6px;
            margin-bottom: 20px;
        }
    </style>
""", unsafe_allow_html=True)

# --- LIVE DATABASES (PATIENT, PRESCRIBER, INVENTORY) ---
PATIENT_DB = {
    "P-2192": {
        "name": "Onyekaba Chukwumuanya Baruch",
        "matric_no": "21/PHARM01/092",
        "institution": "Afe Babalola University, Ado-Ekiti (ABUAD)",
        "age": 24,
        "allergies": ["Penicillins", "Beta-lactam class antibiotics"],
        "history": ["Paracetamol 1g TDS", "Omeprazole 20mg OM"]
    }
}

PRESCRIBER_DB = {
    "DOC-77": {
        "name": "Dr. A. B. Adebayo, MD, FACP",
        "license": "MDCN/REG/44910",
        "department": "Cardiology & Internal Medicine",
        "contact": "ext-4041 / pager-109"
    }
}

INVENTORY_DB = {
    "Amoxicillin 500mg Cap": {"stock": 140, "shelf": "Bay A-3", "price": 12.50, "reorder_lvl": 50},
    "Ciprofloxacin 500mg Tab": {"stock": 0, "shelf": "Bay B-1", "price": 45.00, "reorder_lvl": 30},
    "Paracetamol 500mg Tab": {"stock": 1200, "shelf": "Bay A-1", "price": 1.20, "reorder_lvl": 200},
}

# --- GLOBAL SYSTEM STATE MANAGEMENT ---
if "active_step" not in st.session_state:
    st.session_state.active_step = "1. Prescriber Entry Workspace"
if "selected_patient" not in st.session_state:
    st.session_state.selected_patient = "P-2192"
if "selected_prescriber" not in st.session_state:
    st.session_state.selected_prescriber = "DOC-77"
if "rx_drug" not in st.session_state:
    st.session_state.rx_drug = "Amoxicillin 500mg Cap"
if "rx_qty" not in st.session_state:
    st.session_state.rx_qty = 21
if "override_authenticated" not in st.session_state:
    st.session_state.override_authenticated = False
if "barcode_verified" not in st.session_state:
    st.session_state.barcode_verified = False

# --- INTERCEPT COMPONENT DIALOG MODAL ---
@st.dialog("🚨 CRITICAL SYSTEM HALT: UNMISSABLE MODAL INTERCEPT", width="large")
def trigger_allergy_dialog(p_name, drug, allergies):
    st.markdown(f"""
    <div class="allergy-alert-card">
        <h3 style="color: #991b1b; margin-top:0; font-size:16pt;">🚨 HIGH-RISK THERAPEUTIC CROSS-MATCH DETECTED</h3>
        <p style="color: #374151; font-size:11pt; line-height: 1.6;">
            <b>Patient Record:</b> {p_name}<br>
            <b>Attempted Dispense:</b> <span style="color:#dc2626; font-weight:bold;">{drug}</span><br>
            <b>System Documented Allergies:</b> <span style="color:#dc2626; font-weight:bold;">{', '.join(allergies)}</span>
        </p>
        <p style="color: #991b1b; font-weight: bold; margin-bottom: 0;">
            CRITICAL SAFETY BREACH: The order belongs to a cross-reactive allergen family. 
            The system processing terminal has locked. An authorized medical override key is mandatory.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    passcode = st.text_input("Enter Clinical Security Override Token Key", type="password")
    justification = st.text_area("Provide Formal Clinical Justification Text for Medical Legal Records")
    
    c1, c2 = st.columns(2)
    with c1:
        if st.button("Authorize Prescription Force", type="primary"):
            if passcode == "ABUAD2026" and justification.strip() != "":
                st.session_state.override_authenticated = True
                st.success("Override credential approved. System tracking ledger updated.")
                time.sleep(1.2)
                st.rerun()
            elif passcode != "ABUAD2026":
                st.error("Invalid Security Token Key entered.")
            else:
                st.warning("Justification entry field cannot be empty.")
    with c2:
        if st.button("Cancel & Abort Order"):
            st.session_state.override_authenticated = False
            st.rerun()

# --- SIDEBAR INTERFACE PROGRESS TRACKER ---
with st.sidebar:
    st.markdown("### 🧬 Pipeline Navigation Tracker")
    steps = ["1. Prescriber Entry Workspace", "2. Pharmacist Review Queue", "3. Complete Verification & Dispatch"]
    for step in steps:
        if st.session_state.active_step == step:
            st.markdown(f"**🔵 {step}**")
        else:
            st.markdown(f"⚪ {step}")
    st.markdown("---")
    if st.button("Reset Global App Pipeline"):
        for key in st.session_state.keys():
            del st.session_state[key]
        st.rerun()

# --- BANNER RENDERING ---
st.markdown("""
    <div class="main-header">
        <h1>PharmXpert EMR™</h1>
        <p>Enterprise Integrated Electronic Medical Record & Patient Safety Portal</p>
    </div>
""", unsafe_allow_html=True)

# ----------------------------------------------------
# STEP 1: PRESCRIBER ENTRY WORKSPACE
# ----------------------------------------------------
if st.session_state.active_step == "1. Prescriber Entry Workspace":
    st.subheader("📋 Step 1: Integrated Order Formulation Panel")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("<div class='entity-card'><h4>👤 Patient Selection</h4>", unsafe_allow_html=True)
        p_id = st.selectbox("Select Patient Profile Record", list(PATIENT_DB.keys()))
        p_data = PATIENT_DB[p_id]
        st.markdown(f"""
            **Name:** {p_data['name']}<br>
            **ID:** {p_data['matric_no']}<br>
            **Allergies:** <span style='color:red;'>{', '.join(p_data['allergies'])}</span>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col2:
        st.markdown("<div class='entity-card'><h4>🩺 Prescriber Validation</h4>", unsafe_allow_html=True)
        doc_id = st.selectbox("Select Authorizing Doctor ID", list(PRESCRIBER_DB.keys()))
        doc_data = PRESCRIBER_DB[doc_id]
        st.markdown(f"""
            **Name:** {doc_data['name']}<br>
            **License:** {doc_data['license']}<br>
            **Dept:** {doc_data['department']}
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col3:
        st.markdown("<div class='entity-card'><h4>📦 Stock Inventory Allocator</h4>", unsafe_allow_html=True)
        drug_id = st.selectbox("Formulary Allocation Selector", list(INVENTORY_DB.keys()))
        qty = st.number_input("Dispense Quantity Assignment", min_value=1, value=21)
        drug_data = INVENTORY_DB[drug_id]
        st.markdown(f"""
            **On Hand:** {drug_data['stock']} units<br>
            **Location:** {drug_data['shelf']}<br>
            **Unit Price:** ${drug_data['price']:.2f}
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("---")
    if st.button("Compile & Direct-Route to Pharmacist Verification Queue", type="primary"):
        st.session_state.selected_patient = p_id
        st.session_state.selected_prescriber = doc_id
        st.session_state.rx_drug = drug_id
        st.session_state.rx_qty = qty
        st.session_state.active_step = "2. Pharmacist Review Queue"
        st.rerun()

# ----------------------------------------------------
# STEP 2: PHARMACIST REVIEW QUEUE (THE CONSOLIDATED PROMPT)
# ----------------------------------------------------
elif st.session_state.active_step == "2. Pharmacist Review Queue":
    st.subheader("🛡️ Step 2: Consolidated Pharmacist Verification Queue Prompt")
    st.markdown("Review the cross-linked data components below to confirm total prescription execution accuracy.")
    
    p_profile = PATIENT_DB[st.session_state.selected_patient]
    doc_profile = PRESCRIBER_DB[st.session_state.selected_prescriber]
    inv_profile = INVENTORY_DB[st.session_state.rx_drug]
    
    # 3-COLUMN ENTERPRISE COMPONENT VIEW
    col_p, col_d, col_i = st.columns(3)
    
    with col_p:
        st.markdown(f"""
        <div class="entity-card">
            <h4 style="color:#2563eb; margin-top:0;">👤 PATIENT PROFILE</h4>
            <hr style="margin:8px 0; border:0; border-top:1px solid #e5e7eb;">
            <b>Full Name:</b> {p_profile['name']}<br>
            <b>Matriculation ID:</b> {p_profile['matric_no']}<br>
            **Institution:** {p_profile['institution']}<br>
            <b>Age:</b> {p_profile['age']} Years Old<br>
            <b>System Logged Allergies:</b> <span style="color:#dc2626; font-weight:bold;">{', '.join(p_profile['allergies'])}</span>
        </div>
        """, unsafe_allow_html=True)
        
    with col_d:
        st.markdown(f"""
        <div class="entity-card" style="border-top-color: #0d9488;">
            <h4 style="color:#0d9488; margin-top:0;">🩺 AUTHORIZING PRESCRIBER</h4>
            <hr style="margin:8px 0; border:0; border-top:1px solid #e5e7eb;">
            <b>Clinician Name:</b> {doc_profile['name']}<br>
            <b>MDCN Registration #:</b> {doc_profile['license']}<br>
            <b>Medical Department:</b> {doc_profile['department']}<br>
            <b>Emergency Interface Code:</b> {doc_profile['contact']}
        </div>
        """, unsafe_allow_html=True)
        
    with col_i:
        st.markdown(f"""
        <div class="entity-card" style="border-top-color: #4b5563;">
            <h4 style="color:#4b5563; margin-top:0;">📦 LOGISTICS INVENTORY METRIC</h4>
            <hr style="margin:8px 0; border:0; border-top:1px solid #e5e7eb;">
            <b>Medication Item:</b> {st.session_state.rx_drug}<br>
            <b>Dispense Volume Request:</b> {st.session_state.rx_qty} Units<br>
            <b>Current Available Inventory:</b> {inv_profile['stock']} Units<br>
            <b>Storage Shelving Coordinate:</b> {inv_profile['shelf']}<br>
            <b>Total Calculated Value:</b> ${inv_profile['price'] * st.session_state.rx_qty:,.2f}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 🔍 System Automated Cross-Check Diagnostics")
    
    # 1. CORE ALLERGY CONFLICT MATCH EVALUATOR
    allergy_match = "Amoxicillin" in st.session_state.rx_drug and "Penicillins" in p_profile["allergies"]
    
    # 2. CORE STOCK OUT MATCH EVALUATOR
    stock_available = inv_profile["stock"] >= st.session_state.rx_qty
    
    if allergy_match:
        st.error("⚠️ HARD SAFETYS FAULT: Direct cross-allergen conflict identified between Patient History and Order Item.")
        if not st.session_state.override_authenticated:
            if st.button("💥 Launch Mandatory Structural Intercept Dialog Modal", type="primary"):
                trigger_allergy_dialog(p_profile['name'], st.session_state.rx_drug, p_profile['allergies'])
        else:
            st.success("✅ Cryptographic Security Override Key Verified & Authenticated. Workspace system bypass active.")
    else:
        st.success("✅ Allergy Scan Clear: No therapeutic contradictions found.")
        st.session_state.override_authenticated = True

    if not stock_available:
        st.error(f"❌ MATERIAL OUTCOME FAULT: Insufficient stock levels in inventory database to complete validation.")

    # DISPATCH GATEWAY CONTROLLER
    st.markdown("---")
    if st.session_state.override_authenticated and stock_available:
        if st.button("Authorize Framework Clear & Move to Packaging & Label Scans"):
            inv_profile["stock"] -= st.session_state.rx_qty  # Deduct stock safely
            st.session_state.active_step = "3. Complete Verification & Dispatch"
            st.rerun()
    else:
        st.button("Queue Pipeline Locked — Resolve Warnings Above to Proceed", disabled=True)

# ----------------------------------------------------
# STEP 3: PHYSICAL LABEL SCAN & COMPLETE VERIFICATION
# ----------------------------------------------------
elif st.session_state.active_step == "3. Complete Verification & Dispatch":
    st.subheader("🛡️ Step 3: Hardware Verification Scan & Final Dispatch Outbound")
    
    st.info(f"**Hardware Verification Action Prompt:** Scan medication package barcode barcode for: **{st.session_state.rx_drug}**")
    scan_buffer = st.text_input("USB-HID Hardware Barcode Buffer Emulation Input Stream Field")
    
    if scan_buffer:
        if "500" in scan_buffer or "amox" in scan_buffer.lower():
            st.session_state.barcode_verified = True
            st.success("🎯 Hardware Verification Scan Confirmed. Product NDC signature identity matching validated.")
        else:
            st.error("❌ BARCODE MISMATCH ERROR: Scanned chemical identifier coordinates do not match order ledger tokens.")

    st.markdown("---")
    if st.session_state.barcode_verified:
        st.balloons()
        st.markdown("### 🖨️ Generated Production Container Label Output")
        st.code(f"""
        ====================================================================
        PHARMXPERT EMR CENTRAL DISPENSARY HUB SYSTEM
        --------------------------------------------------------------------
        PATIENT:    {PATIENT_DB[st.session_state.selected_patient]['name']} ({PATIENT_DB[st.session_state.selected_patient]['matric_no']})
        PRESCRIBER: {PRESCRIBER_DB[st.session_state.selected_prescriber]['name']} | Lic: {PRESCRIBER_DB[st.session_state.selected_prescriber]['license']}
        MEDICATION: {st.session_state.rx_drug} | QUANTITY DISPENSED: {st.session_state.rx_qty}
        DIRECTIONS: Take 1 capsule every 8 hours for 7 days until complete.
        --------------------------------------------------------------------
        SECURITY OVERRIDE VALIDATION SIGNATURE TOKEN: AUTH-BYPASS-ABUAD2026-LOGGED
        ====================================================================
        """, language="markdown")
        
        st.success("📱 Automated Adherence Notification Dispatched to Patient Communication Gateway.")
        
        if st.button("Initialize Fresh Medical Prescription Workspace Lifecycle Loop"):
            for key in st.session_state.keys():
                del st.session_state[key]
            st.rerun()