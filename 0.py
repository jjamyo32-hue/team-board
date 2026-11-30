/* 실선으로 구분된 영역 안의 글자색을 초록색으로 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) label,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) p,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) .sec-title,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) label,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) p,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) span,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) small {
    color: #A8D5B5 !important;
}

/* 칠판 제목 글자색도 초록색 */
.chalk-heading {
    color: #A8D5B5 !important;
}

/* 칠판 항목 제목 */
.chalk-field-title {
    color: #A8D5B5 !important;
}

/* 칠판 내용 저장하기 버튼 초록색 복구 */
div[class*="st-key-save_chalk_"] .stButton > button {
    background: linear-gradient(180deg, #1E5240 0%, #133429 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid #0E261E !important;
    font-weight: 700 !important;
}

div[class*="st-key-save_chalk_"] .stButton > button:hover {
    background: linear-gradient(180deg, #276852 0%, #194536 100%) !important;
    color: #FFFFFF !important;
}
