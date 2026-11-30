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

/* 밝은 크림 섹션 카드 (st.container(border=True) 타겟) */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) {
    background: #FFFDF7 !important;
    border: 2px solid #DEC068 !important;
    border-radius: 18px !important;
    padding: 18px 22px !important;
    box-shadow: 0 6px 18px rgba(95, 72, 18, 0.08) !important;
    margin-bottom: 16px !important;
}

div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) label,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) p,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) span {
    color: #141815 !important;
}

/* 모든 칠판을 동일한 짙은 초록색으로 통일 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker),
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) {
    background:
        radial-gradient(ellipse at 18% 15%, rgba(255,255,255,0.04), transparent 45%),
        radial-gradient(ellipse at 80% 85%, rgba(0,0,0,0.12), transparent 55%),
        repeating-linear-gradient(0deg, rgba(255,255,255,0.012) 0px, rgba(255,255,255,0.012) 2px, transparent 2px, transparent 5px),
        linear-gradient(135deg, #245442 0%, #1B4335 45%, #15382B 100%) !important;
    border: 10px solid #8B6334 !important;
    outline: 2px solid #53391B !important;
    border-radius: 12px !important;
    padding: 22px 24px 26px 24px !important;
    box-shadow: inset 0 0 30px rgba(0,0,0,0.30), inset 0 0 6px rgba(255,255,255,0.08), 0 12px 26px rgba(18,49,39,0.28) !important;
    margin-bottom: 18px !important;
    position: relative;
}

/* 칠판 안의 기본 글씨는 흰색 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) label,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) p,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) span,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) small,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) label,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) p,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) span,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) small {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}

/* 칠판 제목 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) .chalk-heading,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) .chalk-heading {
    font-family: 'Gaegu', cursive;
    font-size: 2.05rem;
    font-weight: 700;
    color: #FFE066 !important;
    text-shadow: 0 2px 5px rgba(0,0,0,0.45);
    border-bottom: 2px dashed rgba(255,224,102,0.5);
    padding-bottom: 8px;
    margin-bottom: 14px;
}

/* 칠판 입력 항목 제목 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) .chalk-field-title,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) .chalk-field-title {
    font-family: 'Gaegu', cursive;
    font-size: 1.45rem;
    font-weight: 700;
    color: #FFF3B0 !important;
    margin-bottom: 6px;
}

/* 칠판 내부 입력창 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) textarea,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) input[type="text"],
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) textarea,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) input[type="text"] {
    background-color: rgba(8,28,21,0.85) !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid rgba(255,255,255,0.35) !important;
    border-radius: 6px !important;
    font-size: 0.98rem !important;
    line-height: 1.6 !important;
    box-shadow: inset 0 3px 12px rgba(0,0,0,0.20) !important;
}

div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) textarea::placeholder,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) input::placeholder,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) textarea::placeholder,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) input::placeholder {
    color: rgba(255,255,255,0.65) !important;
    -webkit-text-fill-color: rgba(255,255,255,0.65) !important;
}

/* 칠판 하단 트레이 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) .chalk-tray,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) .chalk-tray {
    margin-top: 14px;
    padding-top: 8px;
    border-top: 4px solid #75522A;
    display: flex;
    justify-content: flex-end;
    align-items: center;
    gap: 10px;
}

/* 두 칠판 내부 버튼은 골드 포인트 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) .stButton > button,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) .stFormSubmitButton > button,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) .stButton > button,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.meeting-chalk-marker) .stFormSubmitButton > button {
    background: linear-gradient(180deg, #FACC15 0%, #EAB308 100%) !important;
    color: #141815 !important;
    border: none !important;
    font-weight: 800 !important;
}

/* 밝은 카드/사이드바 입력창: 흰 배경 + 진한 검정 글씨 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) textarea,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.cream-marker) input[type="text"],
[data-testid="stSidebar"] input[type="text"] {
    background-color: #FFFFFF !important;
    color: #141815 !important;
    -webkit-text-fill-color: #141815 !important;
    border: 1.5px solid #CFAF56 !important;
    border-radius: 10px !important;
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
    background: linear-gradient(180deg, #334155 0%, #334155 60%, #D97706 60%, #B45309 100%);
    border-radius: 3px;
    box-shadow: 0 2px 5px rgba(0,0,0,0.45);
}

/* 버튼 디자인 */
.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(180deg, #1E5240 0%, #133429 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid #0E261E !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding: 0.45rem 1rem !important;
    box-shadow: 0 2px 6px rgba(19, 52, 41, 0.18) !important;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: linear-gradient(180deg, #276852 0%, #194536 100%) !important;
    color: #FFE066 !important;
}

/* 칠판 내부 버튼은 골드 포인트 */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) .stButton > button,
div[data-testid="stVerticalBlockBorderWrapper"]:has(.chalk-marker) .stFormSubmitButton > button {
    background: linear-gradient(180deg, #FACC15 0%, #EAB308 100%) !important;
    color: #141815 !important;
    border: none !important;
    font-weight: 800 !important;
}

/* 탭 스타일 */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #FFF9E2;
    padding: 6px;
    border-radius: 14px;
    border: 1.5px solid #DEC068;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    font-weight: 700;
    color: #4A4024 !important;
    padding: 8px 16px;
}

.stTabs [aria-selected="true"] {
    background-color: #133429 !important;
    color: #FFFFFF !important;
}

.sec-title {
    font-size: 1.15rem;
    font-weight: 800;
    color: #133429;
    margin-bottom: 10px;
}

.badge-done {
    background: #DCFCE7;
    color: #14532D !important;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 800;
}

.badge-ing {
    background: #FEF08A;
    color: #713F12 !important;
    padding: 3px 10px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 800;
}

.member-chip {
    background: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(255, 255, 255, 0.35);
    color: #FFFBEB !important;
    padding: 3px 10px;
    border-radius: 8px;
    font-size: 0.85rem;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# 3. 데이터 관리 함수
# -------------------------
def make_project(name: str) -> dict:
    return {
        "name": name.strip() or "새 팀 프로젝트",
        "deadline": (date.today() + timedelta(days=7)).isoformat(),
        "agenda": "- 주제 범위 확정 및 자료 조사 파트 분배\n- 문헌고찰 및 핵심 근거 자료 취합 일정 조율",
        "decision": "- 최신 공식 가이드라인·학술 자료 우선 활용\n- 발표 자료 초안은 최종 마감 2일 전까지 공유",
        "memos": [],
        "tasks": [],
        "schedule": [],
        "links": [],
        "files": []
    }

def load_store() -> dict:
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                raw = json.load(f)
            if isinstance(raw, dict) and isinstance(raw.get("projects"), dict):
                for _, proj in raw["projects"].items():
                    tpl = make_project(proj.get("name", "팀 프로젝트"))
                    for k, v in tpl.items():
                        proj.setdefault(k, v)
                return raw
            if isinstance(raw, dict):
                proj = make_project(raw.get("name", "기존 과제"))
                for k in ["deadline", "agenda", "decision", "memos", "tasks", "schedule", "links", "files"]:
                    if k in raw:
                        proj[k] = raw[k]
                return {"projects": {"legacy-project": proj}}
        except (json.JSONDecodeError, OSError):
            pass
    default_id = str(uuid.uuid4())[:8]
    return {"projects": {default_id: make_project("우리 조 팀 프로젝트")}}

def save_store():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(st.session_state.store, f, ensure_ascii=False, indent=2)

if "store" not in st.session_state:
    st.session_state.store = load_store()
    save_store()

projects: dict = st.session_state.store["projects"]

# -------------------------
# 4. 사이드바: 프로젝트 허브
# -------------------------
with st.sidebar:
    st.markdown("## 🎓 프로젝트 허브")
    base_url = st.text_input(
        "배포 웹사이트 주소 (공유 링크용)",
        placeholder="https://내앱.streamlit.app",
        help="배포한 웹 주소를 입력하면 팀원 공유용 전체 링크가 생성됩니다."
    )

    with st.form("create_project_form", clear_on_submit=True):
        new_proj_name = st.text_input("새 과제 이름", placeholder="예: 간호학 사례연구 발표")
        if st.form_submit_button("＋ 새 과제 만들기", use_container_width=True):
            if new_proj_name.strip():
                pid = str(uuid.uuid4())[:8]
                projects[pid] = make_project(new_proj_name.strip())
                os.makedirs(os.path.join(UPLOAD_ROOT, pid), exist_ok=True)
                save_store()
                st.query_params["project"] = pid
                st.rerun()
            else:
                st.warning("과제 이름을 입력해 주세요.")

    pids = list(projects.keys())
    q_pid = st.query_params.get("project")

    if pids:
        start_idx = pids.index(q_pid) if q_pid in pids else 0
        selected_id = st.selectbox(
            "현재 작업 중인 과제",
            options=pids,
            index=start_idx,
            format_func=lambda x: f"{projects[x]['name']} ({x})"
        )
        if st.query_params.get("project") != selected_id:
            st.query_params["project"] = selected_id

        st.divider()
        if st.button("🗑 현재 과제 삭제", use_container_width=True):
            shutil.rmtree(os.path.join(UPLOAD_ROOT, selected_id), ignore_errors=True)
            del projects[selected_id]
            save_store()
            if projects:
                st.query_params["project"] = list(projects.keys())[0]
            else:
                st.query_params.clear()
            st.rerun()
    else:
        selected_id = None

# -------------------------
# 5. 메인 화면 상단 히어로 & KPI
# -------------------------
if not selected_id or selected_id not in projects:
    st.info("왼쪽 사이드바에서 새 과제를 만들어 시작해 주세요.")
    st.stop()

p = projects[selected_id]
proj_dir = os.path.join(UPLOAD_ROOT, selected_id)
os.makedirs(proj_dir, exist_ok=True)

st.markdown(f"""
<div class="studio-hero">
    <div>
        <div class="studio-hero-title">📚 {p['name']}</div>
        <div class="studio-hero-sub">TEAM BOARD · 고유 링크 기반 팀 협업 워크스페이스</div>
    </div>
    <div class="studio-pill">프로젝트 ID: {selected_id}</div>
</div>
""", unsafe_allow_html=True)

try:
    dl_date = date.fromisoformat(p["deadline"])
except ValueError:
    dl_date = date.today() + timedelta(days=7)

days_left = (dl_date - date.today()).days
dday_str = f"D-{days_left}" if days_left > 0 else ("D-DAY" if days_left == 0 else f"D+{abs(days_left)}")
task_total = len(p["tasks"])
task_done = sum(1 for t in p["tasks"] if t.get("done"))
task_pct = int(task_done / task_total * 100) if task_total else 0
sch_done = sum(1 for s in p["schedule"] if s.get("done"))

k1, k2, k3, k4 = st.columns(4)
with k1:
    st.markdown(f'<div class="kpi-box"><div class="kpi-top">전체 제출 마감</div><div class="kpi-num">{dday_str}</div><div class="kpi-desc">마감일: {dl_date}</div></div>', unsafe_allow_html=True)
with k2:
    st.markdown(f'<div class="kpi-box"><div class="kpi-top">역할 분담 달성률</div><div class="kpi-num">{task_pct}%</div><div class="kpi-desc">{task_done} / {task_total}개 업무 완료</div></div>', unsafe_allow_html=True)
with k3:
    st.markdown(f'<div class="kpi-box"><div class="kpi-top">세부 일정 진행</div><div class="kpi-num">{sch_done} / {len(p["schedule"])}</div><div class="kpi-desc">초안·대본·중간 점검</div></div>', unsafe_allow_html=True)
with k4:
    st.markdown(f'<div class="kpi-box"><div class="kpi-top">공유 자료 현황</div><div class="kpi-num">{len(p["files"])}파일 · {len(p["links"])}링크</div><div class="kpi-desc">팀 전용 자료실</div></div>', unsafe_allow_html=True)

st.write("")

# 프로젝트 설정 & 공유 링크 카드
col_cfg, col_url = st.columns([1.15, 1])

with col_cfg:
    with st.container(border=True):
        st.markdown('<span class="cream-marker"></span><div class="sec-title">✏️ 기존 과제 이름 및 전체 마감일 수정</div>', unsafe_allow_html=True)
        with st.form(f"meta_form_{selected_id}"):
            f_c1, f_c2 = st.columns([1.4, 1])
            name_in = f_c1.text_input("과제 이름", value=p["name"])
            date_in = f_c2.date_input("전체 제출 마감일", value=dl_date)
            if st.form_submit_button("과제 정보 저장"):
                if name_in.strip():
                    p["name"] = name_in.strip()
                p["deadline"] = date_in.isoformat()
                save_store()
                st.success("과제 이름과 마감일이 변경되었습니다.")
                st.rerun()

with col_url:
    with st.container(border=True):
        st.markdown('<span class="cream-marker"></span><div class="sec-title">🔗 팀원 전용 고유 공유 링크</div>', unsafe_allow_html=True)
        st.caption("고유 프로젝트 ID(`?project=...`) 링크로 접속하면 다른 팀플과 섞이지 않고 이 화면만 열립니다.")
        if base_url.strip():
            full_share = f"{base_url.strip().rstrip('/')}/?project={selected_id}"
            st.code(full_share, language="text")
        else:
            st.code(f"?project={selected_id}", language="text")
            st.caption("왼쪽 사이드바에 배포 주소를 입력하면 전체 공유 URL이 생성됩니다.")

# -------------------------
# 6. 메인 기능 탭
# -------------------------
tab_board, tab_work, tab_files = st.tabs([
    "📌 오늘의 회의 칠판 & 메모",
    "👥 역할 분담 칠판 & 세부 일정",
    "📎 참고 자료 & 과제 파일"
])

# === TAB 1: 회의 칠판 & 메모 ===
with tab_board:
    with st.container(border=True):
        st.markdown('<span class="meeting-chalk-marker"></span><div class="chalk-heading">📌 오늘의 회의 칠판</div>', unsafe_allow_html=True)
        b1, b2 = st.columns(2)
        with b1:
            st.markdown('<div class="chalk-field-title">🟡 핵심 안건</div>', unsafe_allow_html=True)
            ag_val = st.text_area(
                "핵심 안건",
                value=p["agenda"],
                height=145,
                key=f"ag_{selected_id}",
                label_visibility="collapsed"
            )
        with b2:
            st.markdown('<div class="chalk-field-title">⭐ 최종 결정 사항</div>', unsafe_allow_html=True)
            dec_val = st.text_area(
                "최종 결정 사항",
                value=p["decision"],
                height=145,
                key=f"dec_{selected_id}",
                label_visibility="collapsed"
            )

        if st.button("💾 칠판 내용 저장하기", key=f"save_chalk_{selected_id}"):
            p["agenda"] = ag_val
            p["decision"] = dec_val
            save_store()
            st.success("오늘의 회의 칠판 내용이 저장되었습니다!")

        st.markdown("""
        <div class="chalk-tray">
            <div class="chalk-stick-w"></div>
            <div class="chalk-stick-y"></div>
            <div class="chalk-eraser"></div>
        </div>
        """, unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown('<span class="cream-marker"></span><div class="sec-title">📝 실시간 회의 메모</div>', unsafe_allow_html=True)
        with st.form(f"memo_add_{selected_id}", clear_on_submit=True):
            mc1, mc2 = st.columns([5.5, 1])
            m_input = mc1.text_input("메모 입력", placeholder="회의 중 나온 아이디어나 피드백을 빠르게 기록하세요", label_visibility="collapsed")
            if mc2.form_submit_button("추가", use_container_width=True) and m_input.strip():
                p["memos"].append({"id": str(uuid.uuid4())[:8], "text": m_input.strip()})
                save_store()
                st.rerun()

        if not p["memos"]:
            st.caption("아직 등록된 회의 메모가 없습니다.")
        else:
            for idx, m in enumerate(list(p["memos"])):
                m_text = m["text"] if isinstance(m, dict) else str(m)
                m_id = m["id"] if isinstance(m, dict) and "id" in m else str(idx)
                r1, r2 = st.columns([6.5, 1])
                r1.info(f"💬 {m_text}")
                if r2.button("삭제", key=f"mdel_{selected_id}{m_id}{idx}", use_container_width=True):
                    p["memos"].pop(idx)
                    save_store()
                    st.rerun()

# === TAB 2: 역할 분담 칠판 & 세부 일정 ===
with tab_work:
    with st.container(border=True):
        st.markdown('<span class="chalk-marker"></span><div class="chalk-heading">👥 역할 분담 칠판</div>', unsafe_allow_html=True)

        with st.form(f"task_add_{selected_id}", clear_on_submit=True):
            tf1, tf2, tf3 = st.columns([4, 2, 1])
            t_title = tf1.text_input("업무명", placeholder="예: 문헌고찰 정리, 발표 PPT 디자인", label_visibility="collapsed")
            t_who = tf2.text_input("담당자", placeholder="담당 팀원 이름", label_visibility="collapsed")
            if tf3.form_submit_button("등록", use_container_width=True) and t_title.strip() and t_who.strip():
                p["tasks"].append({
                    "id": str(uuid.uuid4())[:8],
                    "task": t_title.strip(),
                    "member": t_who.strip(),
                    "done": False
                })
                save_store()
                st.rerun()

        if task_total > 0:
            st.progress(task_done / task_total)
            st.caption(f"전체 진행률: {task_done} / {task_total} 완료 ({task_pct}%)")

        if not p["tasks"]:
            st.caption("위 입력창에서 팀원별 역할을 등록해 주세요.")
        else:
            for idx, t in enumerate(list(p["tasks"])):
                tid = t.get("id", str(idx))
                c1, c2, c3, c4 = st.columns([4.2, 2, 1.3, 1])
                badge = '<span class="badge-done">완료</span>' if t.get("done") else '<span class="badge-ing">진행 중</span>'
                c1.markdown(f"✏ {t['task']} &nbsp; {badge}", unsafe_allow_html=True)
                c2.markdown(f'<span class="member-chip">👤 {t["member"]}</span>', unsafe_allow_html=True)
                chk = c3.checkbox("완료", value=bool(t.get("done")), key=f"tchk_{selected_id}{tid}{idx}")
                if chk != bool(t.get("done")):
                    t["done"] = chk
                    save_store()
                    st.rerun()
                if c4.button("삭제", key=f"tdel_{selected_id}{tid}{idx}", use_container_width=True):
                    p["tasks"].pop(idx)
                    save_store()
                    st.rerun()

        st.markdown("""
        <div class="chalk-tray">
            <div class="chalk-stick-w"></div>
            <div class="chalk-stick-y"></div>
            <div class="chalk-eraser"></div>
        </div>
        """, unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown('<span class="cream-marker"></span><div class="sec-title">🗓 세부 일정 관리 (전체 마감일 제외 · 중간 단계별 일정)</div>', unsafe_allow_html=True)

        with st.form(f"sch_add_{selected_id}", clear_on_submit=True):
            sf1, sf2, sf3 = st.columns([4, 2, 1])
            s_name = sf1.text_input("세부 일정명", placeholder="예: 보고서 초안 작성, 발표 대본 작성", label_visibility="collapsed")
            s_day = sf2.date_input("일정 날짜", value=date.today(), label_visibility="collapsed")
            if sf3.form_submit_button("추가", use_container_width=True) and s_name.strip():
                p["schedule"].append({
                    "id": str(uuid.uuid4())[:8],
                    "name": s_name.strip(),
                    "date": s_day.isoformat(),
                    "done": False
                })
                p["schedule"].sort(key=lambda x: x.get("date", "9999-12-31"))
                save_store()
                st.rerun()

        if not p["schedule"]:
            st.caption("등록된 세부 일정이 없습니다. 보고서 초안, 발표 대본 등의 일정을 추가해 보세요.")
        else:
            for idx, s in enumerate(list(p["schedule"])):
                sid = s.get("id", str(idx))
                c1, c2, c3, c4 = st.columns([2, 3.8, 1.2, 1])
                c1.markdown(f"📅 {s.get('date', '')}")
                c2.markdown(f"{s.get('name', '')}")
                s_chk = c3.checkbox("완료", value=bool(s.get("done")), key=f"sch_{selected_id}{sid}{idx}")
                if s_chk != bool(s.get("done")):
                    s["done"] = s_chk
                    save_store()
                    st.rerun()
                if c4.button("삭제", key=f"sdel_{selected_id}{sid}{idx}", use_container_width=True):
                    p["schedule"].pop(idx)
                    save_store()
                    st.rerun()

# === TAB 3: 참고 자료 링크 & 과제 파일 ===
with tab_files:
    col_l, col_r = st.columns(2)

    with col_l:
        with st.container(border=True):
            st.markdown('<span class="cream-marker"></span><div class="sec-title">🔗 참고 자료 링크 보드</div>', unsafe_allow_html=True)
            with st.form(f"lnk_add_{selected_id}", clear_on_submit=True):
                l_t = st.text_input("자료 제목", placeholder="예: 질병관리청 국가건강정보포털")
                l_u = st.text_input("URL", placeholder="https://...")
                if st.form_submit_button("링크 추가"):
                    if l_t.strip() and l_u.strip().startswith(("http://", "https://")):
                        p["links"].append({"id": str(uuid.uuid4())[:8], "title": l_t.strip(), "url": l_u.strip()})
                        save_store()
                        st.rerun()
                    else:
                        st.warning("제목과 `http://` 또는 `https://`로 시작하는 주소를 입력해 주세요.")

            if not p["links"]:
                st.caption("등록된 참고 자료 링크가 없습니다.")
            else:
                for idx, lk in enumerate(list(p["links"])):
                    lid = lk.get("id", str(idx))
                    r1, r2 = st.columns([5, 1])
                    r1.link_button(f"🌐 {lk['title']}", lk["url"], use_container_width=True)
                    if r2.button("삭제", key=f"ldel_{selected_id}{lid}{idx}", use_container_width=True):
                        p["links"].pop(idx)
                        save_store()
                        st.rerun()

    with col_r:
        with st.container(border=True):
            st.markdown('<span class="cream-marker"></span><div class="sec-title">📎 만든 과제 파일 업로드</div>', unsafe_allow_html=True)
            up_file = st.file_uploader("과제물 파일 올리기 (보고서·PPT·PDF·이미지 등)", key=f"up_{selected_id}")

            if up_file is not None:
                saved_names = {f["name"] for f in p["files"]}
                if up_file.name not in saved_names:
                    disk_name = f"{uuid.uuid4().hex[:8]}_{up_file.name}"
                    disk_path = os.path.join(proj_dir, disk_name)
                    with open(disk_path, "wb") as fp:
                        fp.write(up_file.getbuffer())
                    p["files"].append({
                        "id": str(uuid.uuid4())[:8],
                        "name": up_file.name,
                        "path": disk_path
                    })
                    save_store()
                    st.success(f"'{up_file.name}' 파일이 업로드되었습니다.")
                    st.rerun()

            if not p["files"]:
                st.caption("업로드된 과제 파일이 없습니다.")
            else:
                for idx, f_obj in enumerate(list(p["files"])):
                    fid = f_obj.get("id", str(idx))
                    r1, r2 = st.columns([5, 1])
                    if os.path.exists(f_obj["path"]):
                        with open(f_obj["path"], "rb") as bin_fp:
                            r1.download_button(
                                label=f"⬇ {f_obj['name']}",
                                data=bin_fp.read(),
                                file_name=f_obj["name"],
                                key=f"dl_{selected_id}{fid}{idx}",
                                use_container_width=True
                            )
                    else:
                        r1.caption(f"⚠️ 파일 없음: {f_obj['name']}")

                    if r2.button("삭제", key=f"fdel_{selected_id}{fid}{idx}", use_container_width=True):
                        if os.path.exists(f_obj["path"]):
                            os.remove(f_obj["path"])
                        p["files"].pop(idx)
                        save_store()
                        st.rerun()
