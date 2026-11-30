import json
import os
import shutil
import uuid
from datetime import date, timedelta
import streamlit as st

# -------------------------
# 1. 페이지 및 경로 설정
# -------------------------
st.set_page_config(
    page_title="TEAM BOARD | 스마트 팀플 워크스페이스",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "team_data.json")
UPLOAD_ROOT = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_ROOT, exist_ok=True)

# -------------------------
# 2. 고대비·프로페셔널 칠판 & 크림-옐로우 UI 스타일
# -------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Gaegu:wght@700&family=Pretendard:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Pretendard', -apple-system, BlinkMacSystemFont, sans-serif;
    color: #141815;
}

/* 전체 배경: 따뜻한 노란 크림 + 미세 모눈/도트 텍스처 */
.stApp {
    background-color: #F7E8A4;
    background-image: radial-gradient(#DFC76B 1px, transparent 1px);
    background-size: 20px 20px;
}

/* 사이드바 스타일 */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #FFFDF5 0%, #FBF0C4 100%);
    border-right: 2px solid #D9BC62;
}

[data-testid="stSidebar"] * {
    color: #1A1F1C !important;
}

/* 최상단 브랜드 히어로 카드 */
.studio-hero {
    background: linear-gradient(135deg, #133429 0%, #1D4D3D 65%, #27634F 100%);
    border: 3px solid #8D6738;
    border-radius: 20px;
    padding: 24px 30px;
    box-shadow: 0 12px 28px rgba(19, 52, 41, 0.22);
    margin-bottom: 20px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
}

.studio-hero-title {
    font-size: 1.9rem;
    font-weight: 800;
    color: #FFFFFF !important;
    letter-spacing: -0.03em;
    margin: 0;
}

.studio-hero-sub {
    font-size: 0.95rem;
    color: #FDE68A !important;
    margin: 6px 0 0 0;
    font-weight: 500;
}

.studio-pill {
    background: rgba(255, 255, 255, 0.14);
    border: 1px solid rgba(253, 230, 138, 0.5);
    color: #FFFBEB !important;
    padding: 8px 16px;
    border-radius: 999px;
    font-size: 0.85rem;
    font-weight: 700;
}

/* 상단 KPI 요약 카드 */
.kpi-box {
    background: #FFFDF7;
    border: 2px solid #DEC068;
    border-radius: 16px;
