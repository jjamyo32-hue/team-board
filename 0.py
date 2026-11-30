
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
    padding: 18px 20px;
    box-shadow: 0 6px 16px rgba(95, 72, 18, 0.08);
    transition: transform 0.15s ease;
}

.kpi-box:hover {
    transform: translateY(-2px);
}

.kpi-top {
    font-size: 0.82rem;
    font-weight: 700;
    color: #6E5924;
    text-transform: uppercase;
    letter-spacing: 0.02em;
}

.kpi-num {
    font-size: 1.75rem;
    font-weight: 800;
    color: #123127;
    margin: 4px 0;
    line-height: 1.15;
}

.kpi-desc {
    font-size: 0.82rem;
    color: #4A4435;
    font-weight: 500;
}

/* 실선으로 구분된 모든 섹션 카드: 칠판과 같은 초록색 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker),
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) {
    background: radial-gradient(circle at 20% 20%, #1E4D3D 0%, #123127 80%) !important;
    border: 2px solid #DEC068 !important;
    border-radius: 18px !important;
    padding: 18px 22px !important;
    box-shadow: 0 6px 18px rgba(18, 49, 39, 0.20) !important;
    margin-bottom: 16px !important;
}

/* 초록색 섹션 안의 글자색만 연초록으로 변경
   기존 폰트 종류·크기·굵기 설정은 그대로 유지 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) label,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) p,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) .sec-title,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) [data-testid="stMarkdownContainer"],
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) label,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) p,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) span,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) small,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) [data-testid="stMarkdownContainer"] {
    color: #A8D5B5 !important;
}

/* 칠판 타이틀 & 서브라벨: 기존 글씨체와 크기 유지 */
.chalk-heading {
    font-family: 'Gaegu', cursive;
    font-size: 2.05rem;
    font-weight: 700;
    color: #A8D5B5 !important;
    text-shadow: 0 2px 4px rgba(0, 0, 0, 0.45);
    border-bottom: 2px dashed rgba(255, 224, 102, 0.5);
    padding-bottom: 8px;
    margin-bottom: 14px;
}

.chalk-field-title {
    font-family: 'Gaegu', cursive;
    font-size: 1.45rem;
    font-weight: 700;
    color: #A8D5B5 !important;
    margin-bottom: 6px;
    letter-spacing: 0.01em;
}

/* 초록색 영역 안의 입력칸은 사진처럼 흰색 유지 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) textarea,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) input[type="text"],
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) textarea,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) input[type="text"],
[data-testid="stSidebar"] input[type="text"] {
    background-color: #FFFFFF !important;
    color: #141815 !important;
    -webkit-text-fill-color: #141815 !important;
    border: 1.5px solid #CFAF56 !important;
    border-radius: 10px !important;
}

div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) textarea::placeholder,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) input::placeholder,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) textarea::placeholder,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) input::placeholder {
    color: #777777 !important;
    -webkit-text-fill-color: #777777 !important;
}

/* 칠판 하단 분필 & 지우개 트레이 장식 */
.chalk-tray {
    margin-top: 14px;
    padding-top: 8px;
    border-top: 4px solid #75522A;
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 10px;
}

.chalk-stick-w {
    width: 34px;
    height: 7px;
    background: #FFFFFF;
    border-radius: 4px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.4);
}

.chalk-stick-y {
    width: 28px;
    height: 7px;
    background: #FDE047;
    border-radius: 4px;
    box-shadow: 0 2px 4px rgba(0,0,0,0.4);
}

.chalk-eraser {
    width: 46px;
    height: 14px;
