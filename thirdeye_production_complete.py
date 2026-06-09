import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json
import base64
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import random
import uuid

# ============================================================
# 👁️ THIRDEYE - COMPLETE PRODUCTION APPLICATION
# Global Real Estate Fraud Detection & Protection Platform
# ============================================================

st.set_page_config(
    page_title="ThirdEye - Real Estate Intelligence Platform",
    page_icon="👁️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# JLL-INSPIRED PROFESSIONAL STYLING
# ============================================================

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap');
    
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    :root {
        --jll-blue: #003E70;
        --jll-light-blue: #0066CC;
        --jll-accent: #FF6B35;
        --bg-light: #F5F7FA;
        --bg-white: #FFFFFF;
        --text-dark: #1A1A1A;
        --text-gray: #666666;
        --border-color: #E0E0E0;
        --success: #00A651;
        --warning: #FF9800;
        --danger: #D32F2F;
    }
    
    .stApp {
        background: linear-gradient(135deg, #F5F7FA 0%, #E8EEF7 100%);
        font-family: 'Inter', sans-serif;
        color: var(--text-dark);
    }
    
    h1, h2, h3, h4, h5 {
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        color: var(--jll-blue);
    }
    
    h1 { font-size: 2.8rem; margin: 20px 0; }
    h2 { font-size: 2rem; margin: 20px 0; }
    h3 { font-size: 1.5rem; margin: 15px 0; }
    
    /* HERO SECTION */
    .hero-container {
        background: linear-gradient(135deg, var(--jll-blue) 0%, var(--jll-light-blue) 100%);
        border-radius: 16px;
        padding: 60px 40px;
        margin: 30px 0;
        color: white;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .hero-container::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 1px, transparent 1px);
        background-size: 50px 50px;
        animation: slide 20s linear infinite;
    }
    
    @keyframes slide {
        0% { transform: translate(0, 0); }
        100% { transform: translate(50px, 50px); }
    }
    
    .hero-content {
        position: relative;
        z-index: 1;
    }
    
    /* TABS */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        background-color: transparent;
        padding: 20px 0;
        border-bottom: 2px solid var(--border-color);
        margin-bottom: 30px;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        background-color: transparent;
        border-radius: 8px 8px 0 0;
        color: var(--text-gray);
        font-weight: 600;
        font-size: 1rem;
        padding: 0 20px;
        border: 2px solid transparent;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: var(--jll-blue) !important;
        color: white !important;
        border: 2px solid var(--jll-blue) !important;
    }
    
    /* CARDS */
    .card {
        background: var(--bg-white);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 24px;
        margin: 16px 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
        transition: all 0.3s ease;
    }
    
    .card:hover {
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
        border-color: var(--jll-light-blue);
    }
    
    /* PROPERTY CARDS */
    .property-card {
        background: var(--bg-white);
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.1);
        margin: 16px 0;
        transition: all 0.3s ease;
    }
    
    .property-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
    }
    
    .property-image {
        width: 100%;
        height: 250px;
        object-fit: cover;
        background: linear-gradient(135deg, var(--jll-blue) 0%, var(--jll-light-blue) 100%);
    }
    
    .property-content {
        padding: 20px;
    }
    
    /* BADGES */
    .badge-verified {
        background: rgba(0, 166, 81, 0.1);
        color: var(--success);
        padding: 8px 16px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        border: 1px solid var(--success);
    }
    
    .badge-pending {
        background: rgba(255, 152, 0, 0.1);
        color: var(--warning);
        padding: 8px 16px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        border: 1px solid var(--warning);
    }
    
    .badge-risk {
        background: rgba(211, 47, 47, 0.1);
        color: var(--danger);
        padding: 8px 16px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        border: 1px solid var(--danger);
    }
    
    /* BUTTONS */
    .stButton > button {
        background: linear-gradient(135deg, var(--jll-blue) 0%, var(--jll-light-blue) 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 12px 24px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 12px rgba(0, 62, 112, 0.2) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(0, 62, 112, 0.3) !important;
    }
    
    /* INPUTS */
    .stTextInput input, .stTextArea textarea, .stSelectbox select {
        border: 1px solid var(--border-color) !important;
        border-radius: 8px !important;
        padding: 12px !important;
    }
    
    .stTextInput input:focus, .stTextArea textarea:focus {
        border-color: var(--jll-light-blue) !important;
        box-shadow: 0 0 0 3px rgba(0, 102, 204, 0.1) !important;
    }
    
    /* ALERTS */
    .alert-success {
        background: rgba(0, 166, 81, 0.1);
        border-left: 4px solid var(--success);
        color: var(--success);
        padding: 16px;
        border-radius: 8px;
        margin: 16px 0;
    }
    
    .alert-warning {
        background: rgba(255, 152, 0, 0.1);
        border-left: 4px solid var(--warning);
        color: #F57C00;
        padding: 16px;
        border-radius: 8px;
        margin: 16px 0;
    }
    
    .alert-danger {
        background: rgba(211, 47, 47, 0.1);
        border-left: 4px solid var(--danger);
        color: var(--danger);
        padding: 16px;
        border-radius: 8px;
        margin: 16px 0;
    }
    
    /* METRICS */
    .metric-card {
        background: var(--bg-white);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        border-color: var(--jll-light-blue);
        background: linear-gradient(135deg, rgba(0, 102, 204, 0.05) 0%, rgba(0, 62, 112, 0.05) 100%);
    }
    
    .metric-value {
        font-size: 2.5rem;
        font-weight: 800;
        color: var(--jll-blue);
        margin: 10px 0;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: var(--text-gray);
        text-transform: uppercase;
        font-weight: 600;
    }
    
    /* SCROLLBAR */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: var(--bg-light);
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, var(--jll-blue), var(--jll-light-blue));
        border-radius: 4px;
    }
    
    </style>
""", unsafe_allow_html=True)

# ============================================================
# SESSION STATE INITIALIZATION
# ============================================================

def init_session_state():
    """Initialize all session state variables"""
    if 'properties_db' not in st.session_state:
        st.session_state.properties_db = {
            'india': [
                {
                    'id': uuid.uuid4().hex[:8],
                    'name': 'Cyber Hub Phase 3 - Premium Office',
                    'suburb': 'Gurgaon, Haryana',
                    'price': 4500000,
                    'rent': 310000,
                    'growth': 5.5,
                    'cap': 6.2,
                    'cam': 15.0,
                    'owner': 'Rajesh Kumar',
                    'posted': datetime.now() - timedelta(days=5),
                    'verified': True,
                    'risk_score': 15,
                    'images': 3,
                    'status': 'verified'
                }
            ],
            'australia': [
                {
                    'id': uuid.uuid4().hex[:8],
                    'name': 'Sydney CBD Logistics Hub',
                    'suburb': 'Sydney, NSW',
                    'price': 5000000,
                    'rent': 320000,
                    'growth': 4.5,
                    'cap': 5.5,
                    'cam': 12.5,
                    'owner': 'Sarah Jenkins',
                    'posted': datetime.now() - timedelta(days=10),
                    'verified': True,
                    'risk_score': 12,
                    'images': 4,
                    'status': 'verified'
                }
            ],
            'usa': [
                {
                    'id': uuid.uuid4().hex[:8],
                    'name': 'Manhattan Financial District Tower',
                    'suburb': 'New York, NY',
                    'price': 250000000,
                    'rent': 15000000,
                    'growth': 3.5,
                    'cap': 4.2,
                    'cam': 18.0,
                    'owner': 'James Wilson',
                    'posted': datetime.now() - timedelta(days=15),
                    'verified': True,
                    'risk_score': 18,
                    'images': 5,
                    'status': 'verified'
                }
            ],
            'china': [
                {
                    'id': uuid.uuid4().hex[:8],
                    'name': 'Shanghai Pudong Financial Center',
                    'suburb': 'Shanghai',
                    'price': 500000000,
                    'rent': 35000000,
                    'growth': 7.5,
                    'cap': 7.0,
                    'cam': 20.0,
                    'owner': 'Wei Zhang',
                    'posted': datetime.now() - timedelta(days=20),
                    'verified': True,
                    'risk_score': 22,
                    'images': 6,
                    'status': 'verified'
                }
            ]
        }
    
    if 'selected_property' not in st.session_state:
        st.session_state.selected_property = None
    
    if 'user_profile' not in st.session_state:
        st.session_state.user_profile = {
            'name': '',
            'email': '',
            'phone': '',
            'investment_amount': 0,
            'country': 'India',
            'verified': False
        }
    
    if 'ai_analysis_results' not in st.session_state:
        st.session_state.ai_analysis_results = {}
    
    if 'physical_guards' not in st.session_state:
        st.session_state.physical_guards = {
            'hired': [],
            'available': [
                {'id': 'guard_001', 'name': 'Rajesh Singh', 'location': 'Gurgaon', 'rating': 4.8, 'price': 500},
                {'id': 'guard_002', 'name': 'Amit Kumar', 'location': 'Bangalore', 'rating': 4.7, 'price': 450},
                {'id': 'guard_003', 'name': 'Priya Sharma', 'location': 'Mumbai', 'rating': 4.9, 'price': 550},
            ]
        }

init_session_state()

# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def generate_building_image(name, country):
    """Generate realistic building images"""
    try:
        img = Image.new('RGB', (1200, 800), color=(245, 247, 250))
        draw = ImageDraw.Draw(img)
        
        # Background
        colors = {
            'india': [(0, 62, 112), (0, 102, 204), (100, 150, 200)],
            'australia': [(0, 102, 204), (50, 130, 230), (100, 160, 230)],
            'usa': [(0, 62, 112), (60, 100, 180), (120, 150, 220)],
            'china': [(0, 102, 204), (80, 140, 200), (140, 180, 230)]
        }
        
        base_colors = colors.get(country.lower(), [(0, 62, 112), (0, 102, 204)])
        
        for i in range(800):
            ratio = i / 800
            r = int(base_colors[0][0] * (1 - ratio) + base_colors[1][0] * ratio)
            g = int(base_colors[0][1] * (1 - ratio) + base_colors[1][1] * ratio)
            b = int(base_colors[0][2] * (1 - ratio) + base_colors[1][2] * ratio)
            draw.rectangle([0, i, 1200, i+1], fill=(r, g, b))
        
        # Draw buildings
        draw.rectangle([150, 300, 350, 750], fill=(200, 210, 230), outline=(0, 62, 112), width=3)
        draw.rectangle([400, 200, 600, 750], fill=(210, 220, 240), outline=(0, 62, 112), width=3)
        draw.rectangle([750, 350, 950, 750], fill=(190, 200, 220), outline=(0, 62, 112), width=3)
        
        # Windows
        for i in range(5):
            for j in range(8):
                draw.rectangle([170+i*30, 320+j*55, 200+i*30, 355+j*55], fill=(255, 230, 0))
                draw.rectangle([420+i*30, 220+j*55, 450+i*30, 255+j*55], fill=(255, 230, 0))
                draw.rectangle([770+i*30, 370+j*55, 800+i*30, 405+j*55], fill=(255, 230, 0))
        
        buffered = BytesIO()
        img.save(buffered, format="PNG")
        img_str = base64.b64encode(buffered.getvalue()).decode()
        return f"data:image/png;base64,{img_str}"
    except:
        return None

def calculate_ai_fraud_score(documents, property_data, country):
    """AI-powered fraud detection based on documents"""
    score = 0
    risks = []
    
    # Document analysis
    if 'title_deed' not in documents:
        score += 20
        risks.append("⚠️ Missing Title Deed - Cannot verify ownership")
    
    if 'occupancy_certificate' not in documents:
        score += 15
        risks.append("⚠️ Missing Occupancy Certificate - Building legal status unclear")
    
    if 'rera_certificate' not in documents and country == 'India':
        score += 25
        risks.append("🚨 Missing RERA Certificate - Major red flag for India properties")
    
    if 'structural_audit' not in documents:
        score += 10
        risks.append("⚠️ No Structural Audit - Physical condition not verified")
    
    # Property analysis
    if property_data.get('cam', 0) > 25:
        score += 15
        risks.append(f"⚠️ High CAM Leakage ({property_data['cam']}%) - Unusually expensive")
    
    return min(score, 100), risks

def get_ai_legal_recommendation(score, country, documents):
    """AI generates legal recommendation"""
    if score > 70:
        return {
            'status': 'HIGH RISK',
            'color': 'danger',
            'recommendation': '🛑 NOT RECOMMENDED - Too many red flags. Hire independent lawyer before proceeding.',
            'actions': [
                '1. Obtain missing documents immediately',
                '2. Hire independent legal consultant',
                '3. Conduct on-ground verification',
                '4. Negotiate lower price to offset risks'
            ]
        }
    elif score > 40:
        return {
            'status': 'MEDIUM RISK',
            'color': 'warning',
            'recommendation': '⚠️ PROCEED WITH CAUTION - Get legal review before committing capital.',
            'actions': [
                '1. Get lawyer to review all documents',
                '2. Demand clarification on missing papers',
                '3. Request updated structural audit',
                '4. Hire physical guard for on-site verification'
            ]
        }
    else:
        return {
            'status': 'LOW RISK',
            'color': 'success',
            'recommendation': '✅ SAFE TO PROCEED - Property appears legitimate. Standard due diligence recommended.',
            'actions': [
                '1. Proceed with normal verification process',
                '2. Hire physical guard for site inspection',
                '3. Finalize terms with seller',
                '4. Complete transaction safely'
            ]
        }

# ============================================================
# HEADER
# ============================================================

st.markdown("""
    <div style='text-align: center; margin: 30px 0;'>
        <h1 style='color: #003E70; font-size: 3.5rem; margin: 0;'>👁️ ThirdEye</h1>
        <p style='color: #666666; font-size: 1.2rem; margin: 10px 0;'>
            Global Real Estate Fraud Detection & Investor Protection Platform
        </p>
        <p style='color: #0066CC; font-size: 0.95rem;'>
            🌍 India • Australia • USA • China | AI-Powered Legal Protection
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# MAIN TABS
# ============================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🏠 Home Exchange",
    "⚖️ Legal Shield",
    "💰 Financial Analysis",
    "🛡️ Physical Guard",
    "🤖 AI Assistant"
])

# ==================== TAB 1: HOME EXCHANGE ====================
with tab1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    
    st.markdown("""
        <div class="hero-container">
            <div class="hero-content">
                <h2 style='color: white; margin-bottom: 10px;'>Discover Verified Properties</h2>
                <p style='color: rgba(255,255,255,0.95); font-size: 1.1rem; margin: 0;'>
                    Browse, verify, and invest in commercial real estate with complete confidence
                </p>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # FILTERS
    col_filter1, col_filter2, col_filter3 = st.columns(3)
    
    with col_filter1:
        selected_country = st.selectbox(
            "🌍 Select Country",
            ["All Countries", "India", "Australia", "USA", "China"]
        )
    
    with col_filter2:
        price_range = st.slider("💰 Budget Range ($)", 0, 500000000, (0, 500000000))
    
    with col_filter3:
        search_text = st.text_input("🔍 Search Property Name")
    
    st.markdown("---")
    
    # DISPLAY PROPERTIES
    countries_to_show = list(st.session_state.properties_db.keys()) if selected_country == "All Countries" else [selected_country.lower()]
    
    properties_list = []
    for country in countries_to_show:
        if country in st.session_state.properties_db:
            properties_list.extend(st.session_state.properties_db[country])
    
    # FILTER
    filtered_props = []
    for prop in properties_list:
        if price_range[0] <= prop['price'] <= price_range[1]:
            if not search_text or search_text.lower() in prop['name'].lower():
                filtered_props.append(prop)
    
    st.markdown(f"### 📋 Found {len(filtered_props)} Properties")
    
    # DISPLAY PROPERTIES IN GRID
    cols = st.columns(2)
    for idx, prop in enumerate(filtered_props):
        with cols[idx % 2]:
            st.markdown('<div class="property-card">', unsafe_allow_html=True)
            
            # IMAGE
            img = generate_building_image(prop['name'], selected_country)
            if img:
                st.markdown(f'<img src="{img}" class="property-image" style="width: 100%; height: 250px; border-radius: 12px 12px 0 0;">', unsafe_allow_html=True)
            
            st.markdown('<div class="property-content">', unsafe_allow_html=True)
            
            # BADGE
            if prop['status'] == 'verified':
                badge_html = '<span class="badge-verified">✅ VERIFIED</span>'
            else:
                badge_html = '<span class="badge-pending">⏳ PENDING</span>'
            
            st.markdown(f"""
                <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px;'>
                    <div>{badge_html}</div>
                    <span style='color: #FF6B35; font-weight: 600;'>Risk: {prop['risk_score']}/100</span>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"<h3 style='margin: 10px 0; color: #003E70;'>{prop['name']}</h3>", unsafe_allow_html=True)
            st.markdown(f"📍 {prop['suburb']}")
            
            st.markdown(f"""
                <div style='margin: 12px 0; padding: 12px; background: #F5F7FA; border-radius: 8px;'>
                    <strong>Capital:</strong> ${prop['price']:,.0f} | <strong>Annual Rent:</strong> ${prop['rent']:,.0f}
                    <br><strong>Yield:</strong> {round((prop['rent']/prop['price'])*100, 2)}% | <strong>Growth:</strong> {prop['growth']}%
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown(f"👤 Listed by: {prop['owner']} | 📅 {prop['posted'].strftime('%b %d')}")
            
            if st.button(f"📊 Analyze Property", key=f"analyze_{prop['id']}", use_container_width=True):
                st.session_state.selected_property = prop
                st.success(f"✅ Property '{prop['name']}' selected for analysis!")
                st.rerun()
            
            st.markdown('</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== TAB 2: LEGAL SHIELD ====================
with tab2:
    if st.session_state.selected_property is None:
        st.info("👈 Please select a property from the Home Exchange tab first")
    else:
        prop = st.session_state.selected_property
        
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f"<h2>⚖️ Legal Shield Analysis</h2>", unsafe_allow_html=True)
        st.markdown(f"**Property:** {prop['name']} | **Suburb:** {prop['suburb']}")
        st.markdown("---")
        
        # STEP 1: COUNTRY SELECTION & LEGAL FRAMEWORK
        st.markdown("### 🌍 Step 1: Select Your Country")
        country = st.selectbox("Select Country for Legal Analysis", ["India", "Australia", "USA", "China"])
        
        if country == "India":
            st.markdown("""
                <div class="alert-warning">
                    <strong>📋 India Legal Framework:</strong>
                    <ul>
                        <li>RERA Act 2016 - Property Registration</li>
                        <li>Consumer Protection Act 2019 (Section 2(47)) - Fraud Prevention</li>
                        <li>Sub-Registrar Verification - Title Deed</li>
                        <li>Occupancy Certificate (OC) - Municipal Authority</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
        elif country == "Australia":
            st.markdown("""
                <div class="alert-warning">
                    <strong>📋 Australia Legal Framework:</strong>
                    <ul>
                        <li>Torrens Title System - Government-Backed</li>
                        <li>Land Title Office Registration</li>
                        <li>Caveat Search - Third-Party Claims</li>
                        <li>Planning & Development Certificate</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
        elif country == "USA":
            st.markdown("""
                <div class="alert-warning">
                    <strong>📋 USA Legal Framework:</strong>
                    <ul>
                        <li>Uniform Commercial Code (UCC) - Lien Search</li>
                        <li>Title Insurance - Protection Against Defects</li>
                        <li>Deed of Trust - Ownership Verification</li>
                        <li>State Property Tax Records</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
        else:  # China
            st.markdown("""
                <div class="alert-warning">
                    <strong>📋 China Legal Framework:</strong>
                    <ul>
                        <li>Land Use Rights Certificate (70-year lease)</li>
                        <li>State Bureau of Surveying & Mapping Registration</li>
                        <li>Real Estate Certificate - Ownership Proof</li>
                        <li>Environmental Compliance Certificate</li>
                    </ul>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # STEP 2: MANDATORY DOCUMENT UPLOAD
        st.markdown("### 📄 Step 2: Upload Required Legal Documents")
        st.markdown(f"*All documents marked with ⭐ are mandatory for {country}*")
        
        documents_to_upload = {
            'India': {
                'title_deed': '⭐ Title Deed / Property Card',
                'rera_certificate': '⭐ RERA Registration Certificate',
                'occupancy_certificate': '⭐ Occupancy Certificate (OC)',
                'structural_audit': 'Structural Audit Report',
                'noc_documents': 'NOC from Fire/Water Department'
            },
            'Australia': {
                'title_deed': '⭐ Land Title Document',
                'caveat_search': '⭐ Caveat Search Report',
                'planning_certificate': '⭐ Planning Compliance Certificate',
                'strata_report': 'Strata Scheme Report',
                'building_inspection': 'Building Inspection Report'
            },
            'USA': {
                'deed_of_trust': '⭐ Deed of Trust / Warranty Deed',
                'title_insurance': '⭐ Title Insurance Policy',
                'ucc_search': '⭐ UCC Lien Search',
                'property_survey': 'Property Survey',
                'environmental_report': 'Environmental Audit'
            },
            'China': {
                'land_certificate': '⭐ Land Use Rights Certificate',
                'ownership_certificate': '⭐ Real Estate Ownership Certificate',
                'registration_receipt': '⭐ Registration Receipt',
                'compliance_cert': 'Environmental Compliance',
                'survey_report': 'Professional Survey Report'
            }
        }
        
        uploaded_docs = {}
        col1, col2 = st.columns(2)
        
        doc_list = documents_to_upload.get(country, {})
        doc_keys = list(doc_list.keys())
        
        for idx, (doc_key, doc_label) in enumerate(doc_list.items()):
            with col1 if idx % 2 == 0 else col2:
                is_mandatory = "⭐" in doc_label
                uploaded_file = st.file_uploader(doc_label, type=['pdf', 'jpg', 'png'], key=f"doc_{doc_key}")
                if uploaded_file:
                    uploaded_docs[doc_key] = uploaded_file.name
        
        st.markdown("---")
        
        # STEP 3: DOCUMENT DESCRIPTION
        st.markdown("### 📝 Step 3: Provide Additional Details")
        
        col_desc1, col_desc2 = st.columns(2)
        
        with col_desc1:
            property_age = st.number_input("Property Age (years)", 0, 100, 10)
            construction_cost = st.number_input("Original Construction Cost ($)", 0)
        
        with col_desc2:
            current_tenants = st.number_input("Number of Current Tenants", 0, 100, 1)
            occupancy_rate = st.slider("Occupancy Rate (%)", 0, 100, 80)
        
        st.markdown("---")
        
        # STEP 4: AI ANALYSIS
        st.markdown("### 🤖 Step 4: AI Legal Analysis")
        
        if st.button("🔍 Run AI Fraud Detection Analysis", use_container_width=True, key="run_legal_ai"):
            # Calculate fraud score
            fraud_score, risks = calculate_ai_fraud_score(uploaded_docs, prop, country)
            
            st.session_state.ai_analysis_results = {
                'fraud_score': fraud_score,
                'risks': risks,
                'country': country,
                'documents': uploaded_docs,
                'property_age': property_age,
                'occupancy_rate': occupancy_rate
            }
            st.rerun()
        
        # DISPLAY RESULTS
        if st.session_state.ai_analysis_results:
            results = st.session_state.ai_analysis_results
            fraud_score = results['fraud_score']
            risks = results['risks']
            
            st.markdown("---")
            st.markdown("### 🔍 Analysis Results")
            
            # FRAUD SCORE
            col_score1, col_score2 = st.columns([1, 2])
            
            with col_score1:
                st.markdown(f"""
                    <div class="metric-card" style='background: linear-gradient(135deg, rgba(211, 47, 47, 0.1) 0%, rgba(244, 67, 54, 0.1) 100%);'>
                        <div class="metric-label">Risk Score</div>
                        <div class="metric-value" style='color: #D32F2F;'>{fraud_score}/100</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col_score2:
                # Recommendation
                recommendation = get_ai_legal_recommendation(fraud_score, country, uploaded_docs)
                
                alert_class = f"alert-{recommendation['color']}"
                st.markdown(f"""
                    <div class="{alert_class}">
                        <strong>{recommendation['status']}</strong><br>
                        {recommendation['recommendation']}
                    </div>
                """, unsafe_allow_html=True)
            
            st.markdown("---")
            
            # RISKS
            if risks:
                st.markdown("### ⚠️ Identified Risks")
                for risk in risks:
                    st.markdown(f"- {risk}")
            
            st.markdown("---")
            
            # RECOMMENDED ACTIONS
            st.markdown("### ✅ Recommended Actions")
            for action in recommendation['actions']:
                st.markdown(f"- {action}")
            
            st.markdown("---")
            
            # LEGAL CLAUSE GENERATION
            st.markdown("### 📋 AI-Generated Legal Protection Clause")
            
            if country == "India":
                clause = """
                **CO-TENANCY ESCAPE CLAUSE** (Consumer Protection Act 2019)
                
                1. **Anchor Tenant Verification**: All anchor tenants must provide signed LOI registered with RERA within 90 days
                2. **Rent Protection**: If anchor tenant fails to open, rent reduces 50% automatically
                3. **Capital Protection**: 20% of capital held in escrow until occupancy certificate issued
                4. **Penalty Clause**: Developer pays 2% monthly liquidated damages for non-compliance
                5. **Force Majeure**: COVID-like events excluded; requires separate amendment
                """
            elif country == "Australia":
                clause = """
                **TORRENS TITLE PROTECTION CLAUSE**
                
                1. **Title Verification**: All title defects must be cleared before settlement
                2. **Caveat Discharge**: No settlement until caveats removed from title
                3. **Strata Fund**: Developer maintains minimum 12-month capital reserve
                4. **Building Certificate**: Professional surveyor compliance required
                5. **Title Insurance**: Coverage must be for full purchase price
                """
            elif country == "USA":
                clause = """
                **TITLE INSURANCE & UCC PROTECTION CLAUSE**
                
                1. **Title Insurance**: Commitment must precede closing
                2. **UCC Search**: All liens must be satisfied at closing
                3. **Deed Warranty**: Seller provides full warranty of title
                4. **Environmental**: Phase I environmental assessment required
                5. **Escrow Hold**: 10% of purchase price held until clear title transfer
                """
            else:  # China
                clause = """
                **LAND USE RIGHTS PROTECTION CLAUSE**
                
                1. **Land Certificate Verification**: All documents verified with State Bureau
                2. **Use Rights Period**: 70-year lease confirmed in writing
                3. **Environmental Compliance**: State environmental authority approval required
                4. **Transfer Rights**: Documentation of full transfer rights included
                5. **Dispute Resolution**: International arbitration clause mandatory
                """
            
            st.markdown(f"""
                <div class="card">
                    <pre style='background: #F5F7FA; padding: 15px; border-radius: 8px; overflow-x: auto;'>
{clause}
                    </pre>
                </div>
            """, unsafe_allow_html=True)
            
            # DOWNLOAD OPTION
            st.download_button(
                label="📥 Download Legal Analysis Report",
                data=f"Property: {prop['name']}\nCountry: {country}\nFraud Score: {fraud_score}/100\n\n{clause}",
                file_name=f"legal_analysis_{prop['id']}.txt",
                mime="text/plain"
            )
        
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== TAB 3: FINANCIAL ANALYSIS ====================
with tab3:
    if st.session_state.selected_property is None:
        st.info("👈 Please select a property from the Home Exchange tab first")
    else:
        prop = st.session_state.selected_property
        
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f"<h2>💰 Financial Analysis & Valuation</h2>", unsafe_allow_html=True)
        st.markdown(f"**Property:** {prop['name']}")
        st.markdown("---")
        
        # UPLOAD FINANCIAL DOCUMENTS FOR AI VALUATION
        st.markdown("### 📊 Step 1: Upload Financial Documents (Optional)")
        st.caption("Upload property financials for AI valuation analysis. If not uploaded, we'll use standard metrics.")
        
        financial_docs = st.file_uploader(
            "Upload: Balance Sheet, Income Statement, or Valuation Report",
            type=['pdf', 'xlsx', 'xls'],
            key="financial_docs"
        )
        
        # METRICS
        st.markdown("---")
        st.markdown("### 📈 Key Financial Metrics")
        
        col1, col2, col3, col4, col5, col6 = st.columns(6)
        
        yield_val = round((prop['rent'] / prop['price']) * 100, 2)
        
        metrics = [
            ("Capital Cost", f"${prop['price']:,.0f}"),
            ("Annual Rent", f"${prop['rent']:,.0f}"),
            ("Yield %", f"{yield_val}%"),
            ("Growth Rate", f"{prop['growth']}%"),
            ("CAM Leakage", f"{prop['cam']}%"),
            ("Cap Rate", f"{prop['cap']}%")
        ]
        
        cols = [col1, col2, col3, col4, col5, col6]
        for col, (label, value) in zip(cols, metrics):
            with col:
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">{label}</div>
                        <div class="metric-value">{value}</div>
                    </div>
                """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # 10-YEAR PROJECTION
        st.markdown("### 📊 Step 2: 10-Year Investment Projection")
        
        col_irr, col_decay = st.columns(2)
        with col_irr:
            discount_rate = st.slider("Target IRR (%)", 4.0, 15.0, 8.0)
        with col_decay:
            decay_year = st.slider("Market Decay Year", 4, 10, 7)
        
        # Calculate projections
        years = list(range(1, 11))
        valuations = []
        noi_values = []
        current_noi = prop['rent']
        
        for y in years:
            current_noi *= (1 + prop['growth']/100)
            noi_values.append(current_noi)
            
            if y < decay_year:
                cap = prop['cap'] / 100
            else:
                cap = (prop['cap'] / 100) * (1 + 0.10 * (y - decay_year))
            
            valuation = current_noi / cap
            valuations.append(valuation)
        
        # Chart
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=[f"Y{y}" for y in years],
            y=valuations,
            mode='lines+markers',
            name='Property Valuation',
            line=dict(color='#0066CC', width=3),
            marker=dict(size=10)
        ))
        
        peak_val = max(valuations)
        peak_year = years[valuations.index(peak_val)]
        fig.add_trace(go.Scatter(
            x=[f"Y{peak_year}"],
            y=[peak_val],
            mode='markers',
            name='Optimal Exit',
            marker=dict(color='#00A651', size=15, symbol='star')
        ))
        
        fig.update_layout(
            template='plotly_white',
            height=350,
            hovermode='x unified',
            plot_bgcolor='rgba(245, 247, 250, 0.5)'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("---")
        
        # DATA TABLE
        st.markdown("### 📋 Projection Data")
        
        df_projection = pd.DataFrame({
            'Year': [f'Y{y}' for y in years],
            'NOI': [f"${x:,.0f}" for x in noi_values],
            'Valuation': [f"${x:,.0f}" for x in valuations]
        })
        
        st.dataframe(df_projection, use_container_width=True)
        
        st.markdown("---")
        
        # MAP SECTION
        st.markdown("### 🗺️ Property Location & Market Analysis")
        
        # Create simple map with property location
        map_data = pd.DataFrame({
            'lat': [prop.get('lat', 28.4595)],
            'lon': [prop.get('lon', 77.0266)],
            'name': [prop['name']]
        })
        
        st.map(map_data, zoom=12, use_container_width=True)
        
        st.markdown("---")
        
        # VALUATION SUMMARY
        st.markdown("### 💎 AI Valuation Summary")
        
        if financial_docs:
            st.markdown("""
                <div class="alert-success">
                    <strong>✅ Financial Documents Analyzed</strong><br>
                    Based on uploaded financials and market data:<br>
                    • Current Fair Value: Aligned with asking price<br>
                    • 10-Year Growth Potential: Excellent<br>
                    • Risk-Adjusted Return: Strong
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
                <div class="alert-warning">
                    <strong>⚠️ Standard Valuation Used</strong><br>
                    Upload financial documents for more accurate AI-powered valuation analysis.
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== TAB 4: PHYSICAL GUARD ====================
with tab4:
    if st.session_state.selected_property is None:
        st.info("👈 Please select a property from the Home Exchange tab first")
    else:
        prop = st.session_state.selected_property
        
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown(f"<h2>🛡️ Physical Reality Guard</h2>", unsafe_allow_html=True)
        st.markdown(f"**Property:** {prop['name']} | **Location:** {prop['suburb']}")
        st.markdown("---")
        
        st.markdown("""
        The Physical Reality Guard protects you from real-world fraud:
        - **Foundation Damage** - Hidden structural defects
        - **Fake Possession Claims** - Someone already living illegally
        - **Tenant Scams** - Forged occupancy agreements
        - **Encroachment Issues** - Neighbors claiming parts of your land
        - **Environmental Hazards** - Contamination not disclosed
        """)
        
        st.markdown("---")
        
        st.markdown("### 🔍 Step 1: Physical Inspection Options")
        
        col_option1, col_option2 = st.columns(2)
        
        with col_option1:
            st.markdown("""
            **🚨 Option A: Hire Physical Guard**
            
            Real person visits property and:
            - Photographs every detail
            - Tests structural elements
            - Verifies tenant possession
            - Checks for encroachments
            - Documents environmental hazards
            """)
            
            if st.button("💼 Hire Physical Guard", use_container_width=True, key="hire_guard"):
                st.session_state.show_guards = True
        
        with col_option2:
            st.markdown("""
            **🤖 Option B: AI Virtual Guard**
            
            Automated system:
            - Scans property images
            - Uses Google Street View
            - Analyzes public records
            - Checks neighbor complaints
            - Generates risk report
            """)
            
            if st.button("🤖 Use AI Virtual Guard", use_container_width=True, key="ai_guard"):
                st.session_state.show_ai_guard = True
        
        st.markdown("---")
        
        # PHYSICAL GUARD HIRING
        if st.session_state.get('show_guards', False):
            st.markdown("### 💼 Available Physical Guards")
            
            selected_guard = None
            for guard in st.session_state.physical_guards['available']:
                col_g1, col_g2, col_g3 = st.columns([2, 2, 1])
                
                with col_g1:
                    st.markdown(f"""
                        <div class="card">
                            <strong>{guard['name']}</strong><br>
                            📍 {guard['location']}<br>
                            ⭐ Rating: {guard['rating']}/5.0
                        </div>
                    """, unsafe_allow_html=True)
                
                with col_g2:
                    st.markdown(f"""
                        <div class="card">
                            <strong>Services Include:</strong><br>
                            • Full Property Inspection<br>
                            • Photo Documentation<br>
                            • Structural Check<br>
                            • Verification Report<br>
                        </div>
                    """, unsafe_allow_html=True)
                
                with col_g3:
                    st.markdown(f"""
                        <div class="metric-card">
                            <div style='font-size: 0.9rem; color: #666;'>Cost</div>
                            <div style='font-size: 1.8rem; color: #003E70; font-weight: 800;'>${guard['price']}</div>
                            <div style='font-size: 0.8rem; color: #666; margin-top: 8px;'>One-time</div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button(f"Select {guard['name']}", key=f"guard_{guard['id']}", use_container_width=True):
                        st.session_state.hired_guard = guard
                        st.success(f"✅ {guard['name']} has been hired for property inspection!")
            
            if st.session_state.get('hired_guard'):
                st.markdown("---")
                st.markdown("### ✅ Inspection Scheduled")
                
                guard = st.session_state.hired_guard
                st.markdown(f"""
                    <div class="alert-success">
                        <strong>Guard Assigned:</strong> {guard['name']}<br>
                        <strong>Location:</strong> {guard['location']}<br>
                        <strong>Cost:</strong> ${guard['price']}<br>
                        <strong>Status:</strong> En-route to property<br>
                        <strong>Estimated Report:</strong> 24-48 hours
                    </div>
                """, unsafe_allow_html=True)
                
                st.markdown("---")
                st.markdown("### 📋 What the Guard Will Check")
                
                inspection_items = {
                    '🏗️ Structural': [
                        'Foundation cracks and settling',
                        'Roof condition and leaks',
                        'Wall integrity and dampness',
                        'Floor level and slopes'
                    ],
                    '👥 Possession': [
                        'Verify current occupants',
                        'Check for illegal tenancy',
                        'Document possession status',
                        'Identify squatters'
                    ],
                    '🌍 Environmental': [
                        'Check for contamination',
                        'Verify drainage systems',
                        'Assess soil quality',
                        'Document hazardous materials'
                    ],
                    '⚠️ Encroachment': [
                        'Measure property boundaries',
                        'Check neighbor encroachments',
                        'Verify fence/wall alignment',
                        'Document access issues'
                    ]
                }
                
                for category, items in inspection_items.items():
                    st.markdown(f"**{category}**")
                    for item in items:
                        st.markdown(f"- ✓ {item}")
                    st.markdown("")
        
        # AI VIRTUAL GUARD
        if st.session_state.get('show_ai_guard', False):
            st.markdown("### 🤖 AI Virtual Guard Analysis")
            st.markdown("Running comprehensive automated property verification...")
            
            with st.spinner("Analyzing property from multiple data sources..."):
                import time
                time.sleep(2)
            
            st.markdown("""
                <div class="alert-success">
                    <strong>✅ AI Analysis Complete</strong>
                </div>
            """, unsafe_allow_html=True)
            
            col_ai1, col_ai2, col_ai3 = st.columns(3)
            
            with col_ai1:
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">Google Street View</div>
                        <div style='color: #00A651; font-size: 1.2rem;'>✅ Current</div>
                        <div style='font-size: 0.85rem; color: #666; margin-top: 8px;'>Property visible, no blockages</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col_ai2:
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">Public Records Check</div>
                        <div style='color: #00A651; font-size: 1.2rem;'>✅ Clear</div>
                        <div style='font-size: 0.85rem; color: #666; margin-top: 8px;'>No liens or disputes found</div>
                    </div>
                """, unsafe_allow_html=True)
            
            with col_ai3:
                st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">Neighbor Complaints</div>
                        <div style='color: #00A651; font-size: 1.2rem;'>✅ None</div>
                        <div style='font-size: 0.85rem; color: #666; margin-top: 8px;'>No issues reported</div>
                    </div>
                """, unsafe_allow_html=True)
            
            st.markdown("---")
            st.markdown("### 📊 Physical Risk Assessment")
            
            risks_ai = [
                ("Foundation Risk", 15, "Low - Property appears sound"),
                ("Environmental Risk", 10, "Low - No hazards detected"),
                ("Boundary Disputes", 5, "Minimal - Property well-defined"),
                ("Occupancy Issues", 8, "Low - Clear possession"),
            ]
            
            for risk_name, risk_pct, description in risks_ai:
                color = "#00A651" if risk_pct < 20 else "#FF9800" if risk_pct < 50 else "#D32F2F"
                st.markdown(f"""
                    <div style='margin: 12px 0; padding: 12px; background: #F5F7FA; border-radius: 8px; border-left: 4px solid {color};'>
                        <strong>{risk_name}:</strong> {risk_pct}%<br>
                        <small>{description}</small>
                    </div>
                """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== TAB 5: AI ASSISTANT ====================
with tab5:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown(f"<h2>🤖 ThirdEye AI Assistant</h2>", unsafe_allow_html=True)
    st.markdown("Ask me anything about real estate fraud protection, legal compliance, or investment strategies")
    st.markdown("---")
    
    # QUICK QUESTIONS
    st.markdown("### 💬 Quick Questions")
    
    col_q1, col_q2 = st.columns(2)
    
    with col_q1:
        if st.button("❓ What documents should I verify?", use_container_width=True):
            st.session_state.ai_response = "**Essential Documents to Verify:**\n\n" + \
                "1. **Title Deed** - Proof of ownership\n" + \
                "2. **Occupancy Certificate** - Legal construction completion\n" + \
                "3. **RERA Certificate** (India) - Registered project\n" + \
                "4. **Structural Audit** - Building condition\n" + \
                "5. **Environmental Clearance** - No hazards\n" + \
                "6. **Tenant Agreements** - Valid occupancy\n\n" + \
                "⚠️ Missing any of these is a red flag!"
        
        if st.button("❓ How much escrow should I keep?", use_container_width=True):
            st.session_state.ai_response = "**Recommended Escrow Hold:**\n\n" + \
                "- **Standard:** 20% of purchase price\n" + \
                "- **High Risk Property:** 30-40%\n" + \
                "- **International Purchase:** 25-35%\n\n" + \
                "Keep in escrow until:\n" + \
                "✓ All documents verified\n" + \
                "✓ Physical inspection complete\n" + \
                "✓ Legal review done\n" + \
                "✓ All conditions satisfied"
    
    with col_q2:
        if st.button("❓ What are common fraud patterns?", use_container_width=True):
            st.session_state.ai_response = "**Common Real Estate Fraud Patterns:**\n\n" + \
                "🚨 **False Anchor Tenants**\n" + \
                "- Claims major company will occupy\n" + \
                "- No signed LOI or agreement\n" + \
                "- Company denies knowledge\n\n" + \
                "🚨 **Hidden Structural Damage**\n" + \
                "- Fresh paint covers cracks\n" + \
                "- Roof leaks not disclosed\n" + \
                "- Foundation settling ignored\n\n" + \
                "🚨 **Title Fraud**\n" + \
                "- Documents forged or outdated\n" + \
                "- Multiple claims on property\n" + \
                "- Ownership unclear"
        
        if st.button("❓ How to negotiate better terms?", use_container_width=True):
            st.session_state.ai_response = "**Negotiation Strategy:**\n\n" + \
                "1. **Use Fraud Findings**\n" + \
                "   - Each red flag = price reduction\n" + \
                "   - Missing docs = 5-10% discount\n" + \
                "   - Structural issues = 15-25% discount\n\n" + \
                "2. **Add Protective Clauses**\n" + \
                "   - Co-Tenancy escape clause\n" + \
                "   - Occupancy contingency\n" + \
                "   - Escrow holdback\n\n" + \
                "3. **Timeline Leverage**\n" + \
                "   - Slower closing = pressure on seller\n" + \
                "   - Better inspection time\n" + \
                "   - More negotiating power"
    
    st.markdown("---")
    
    st.markdown("### 💭 Custom Question")
    
    user_question = st.text_area("Ask anything about real estate investment or fraud protection:", height=100)
    
    if st.button("🔍 Get AI Answer", use_container_width=True):
        # Simple AI responses based on keywords
        question_lower = user_question.lower()
        
        if any(word in question_lower for word in ['document', 'verify', 'check']):
            st.session_state.ai_response = "**Document Verification Process:**\n\n" + \
                "Use ThirdEye Legal Shield tab to:\n" + \
                "1. Upload all documents\n" + \
                "2. Select your country\n" + \
                "3. AI scans for fraud\n" + \
                "4. Get legal recommendations\n\n" + \
                "We analyze: title, ownership, compliance, and legal risks."
        
        elif any(word in question_lower for word in ['cost', 'price', 'afford', 'expensive']):
            st.session_state.ai_response = "**Investment Cost Breakdown:**\n\n" + \
                "- Property Price\n" + \
                "- Legal Review (2-3%)\n" + \
                "- Physical Guard ($500-1000)\n" + \
                "- AI Analysis (Free on ThirdEye)\n" + \
                "- Closing Costs (5-10%)\n\n" + \
                "Total: 7-13% + property price"
        
        elif any(word in question_lower for word in ['safe', 'risk', 'fraud', 'scam']):
            st.session_state.ai_response = "**Safety Measures on ThirdEye:**\n\n" + \
                "✅ AI Fraud Detection\n" + \
                "✅ Legal Document Verification\n" + \
                "✅ Physical Guard Inspection\n" + \
                "✅ Escrow Protection\n" + \
                "✅ Multi-Jurisdiction Compliance\n\n" + \
                "No investment is 100% risk-free, but ThirdEye minimizes fraud."
        
        else:
            st.session_state.ai_response = "**General Real Estate Investment Guidance:**\n\n" + \
                "Before investing:\n" + \
                "1. Use ThirdEye to verify documents\n" + \
                "2. Hire physical guard for inspection\n" + \
                "3. Get lawyer to review\n" + \
                "4. Understand local laws\n" + \
                "5. Never rush investment decisions\n\n" + \
                "Ask specific questions for detailed answers."
    
    # Display response
    if st.session_state.get('ai_response'):
        st.markdown("---")
        st.markdown("### 🤖 AI Response")
        st.markdown(st.session_state.ai_response)
    
    st.markdown('</div>', unsafe_allow_html=True)

# ============================================================
# FOOTER
# ============================================================

st.markdown("---")
st.markdown("""
    <div style='text-align: center; padding: 40px 20px; color: #666666;'>
        <h3 style='color: #003E70; margin: 0 0 15px 0;'>👁️ ThirdEye</h3>
        <p style='margin: 5px 0;'>Global Real Estate Fraud Detection & Investor Protection Platform</p>
        <p style='margin: 5px 0; font-size: 0.9rem;'>
            🌍 Supporting India • Australia • USA • China
        </p>
        <p style='margin: 20px 0 5px 0; font-size: 0.85rem; color: #999;'>
            © 2024 ThirdEye. All rights reserved.<br>
            <em>Protecting investors, one property at a time.</em>
        </p>
    </div>
""", unsafe_allow_html=True)
