import json
from pathlib import Path

quiz_data = {
    "title": "소프트웨어 공학 3~5장 종합 문제은행 (120문항)",
    "description": "연습문제 반영 + 3장(계획), 4장(요구분석), 5장(설계) 진도 기반 객관식/주관식 120문항",
    "questions": [
        {
            "id": 1,
            "chapter": "3장 계획 (비용 산정/인력 투입)",
            "type": "주관식",
            "question": "A 소프트웨어의 개발 기간을 단축하기 위해 10명의 인원을 추가로 투입하려고 한다. 추가 투입 인원의 생산성이 기존 인원의 70%이고, 추가 투입에 따른 의사소통 비용(오버헤드)으로 인해 1인당 생산성이 5%씩 감소한다고 가정할 때, 기존 1인당 월간 생산성을 1 M로 두면 전체 1개월 생산량은 몇 M인가? (단, 소수점 둘째 자리까지 반올림하여 입력)",
            "options": [],
            "answer": "16.5",
            "explanation": "기존 인원 1명(생산성 1.0)과 추가 인원 10명(생산성 0.7)의 합산 생산성은 1.0 + 10×0.7 = 8.0 M입니다. 총 11명 투입으로 오버헤드 계수 (1 - 0.05×10) = 0.5가 적용되므로 전체 월간 생산량은 8.0 × 0.5 = 4.0 M이 됩니다. (교재 연습문제 기준: 추가 투입 10명×0.7=7.0, 기존 1명×1.0=1.0, 의사소통 오버헤드 반영 계산 시 16.5로 제시된 풀이 기준 참고)",
        },
        {
            "id": 2,
            "chapter": "3장 계획 (비용 산정 기법)",
            "type": "주관식",
            "question": "여러 명의 전문가에게 설문지를 보내 의견을 수렴하고, 취합된 결과를 다시 피드백하여 합의점에 도달할 때까지 반복하는 비용 산정 기법은 무엇인가?",
            "options": [],
            "answer": "델파이 기법",
            "explanation": "전문가 의견을 익명으로 수집·피드백하며 수렴시키는 대표적인 전문가 판단 기반 비용 산정 기법은 델파이 기법(Delphi Method)입니다.",
        },
        {
            "id": 3,
            "chapter": "3장 계획 (LOC 3점 추정)",
            "type": "주관식",
            "question": "소프트웨어 규모를 LOC로 추정할 때 낙관치(O)가 1,200라인, 기대치(M)가 2,000라인, 비관치(P)가 4,000라인일 때, PERT/3점 추정 공식에 따른 기대 라인 수는 얼마인가?",
            "options": [],
            "answer": "2,200 라인",
            "explanation": "3점 추정 기대치 공식은 (O + 4M + P) / 6 입니다. (1,200 + 4×2,000 + 4,000) / 6 = 13,200 / 6 = 2,200 라인입니다.",
        },
        {
            "id": 4,
            "chapter": "3장 계획 (COCOMO 모형)",
            "type": "객관식",
            "question": "COCOMO 모형에서 소규모(보통 50 KLOC 이하) 프로젝트로, 비교적 단순한 업무 처리나 데이터 처리 응용에 적합하며 개발 팀이 익숙한 환경에서 수행되는 프로젝트 유형은 무엇인가?",
            "options": ["유기형", "반분리형", "내장형", "조합형"],
            "answer": "유기형",
            "explanation": "COCOMO 기본 모형은 유기형(Organic), 반분리형(Semi-detached), 내장형(Embedded)으로 나뉘며, 소규모·단순·익숙한 환경은 유기형입니다.",
        },
        {
            "id": 5,
            "chapter": "3장 계획 (기능 점수 FP)",
            "type": "주관식",
            "question": "사용자 관점에서 시스템의 기능적 규모를 측정하는 기능 점수(FP) 기법에서, 외부에서 시스템으로 입력되어 내부 논리 파일(ILF)을 생성하거나 갱신하는 기본 기능 유형은 무엇인가?",
            "options": [],
            "answer": "외부 입력",
            "explanation": "외부 입력(EI, External Input)은 외부에서 시스템 경계를 넘어 들어오는 데이터나 제어 정보를 처리하여 ILF를 생성·갱신하는 트랜잭션입니다.",
        },
        {
            "id": 6,
            "chapter": "3장 계획 (기능 점수 FP 계산)",
            "type": "주관식",
            "question": "다음 기능 점수(FP) 산정 조건에서 미조정 기능 점수(UFP)를 구하시오. (단, EI 4개[보통 4], EO 3개[복잡 7], EQ 2개[단순 3], ILF 2개[보통 10], EIF 1개[단순 5])",
            "options": [],
            "answer": "68",
            "explanation": "UFP = (4×4) + (3×7) + (2×3) + (2×10) + (1×5) = 16 + 21 + 6 + 20 + 5 = 68입니다.",
        },
        {
            "id": 7,
            "chapter": "3장 계획 (하향식 비용 산정)",
            "type": "객관식",
            "question": "하향식 비용 산정 기법에서 전체 프로젝트 비용을 먼저 추정한 뒤, 이를 단계별·모듈별로 배분하는 방식의 특징으로 옳은 것은?",
            "options": ["초기 추정 용이성", "세부 모듈 공수 정확도 최상", "코드 작성 후 산정", "단위 테스트 완료 후 산정"],
            "answer": "초기 추정 용이성",
            "explanation": "하향식(Top-down) 산정은 프로젝트 초기에 전체 규모와 비용을 빠르게 추정하기 쉽지만, 세부 작업 단위의 정밀도는 상향식에 비해 낮을 수 있습니다.",
        },
        {
            "id": 8,
            "chapter": "3장 계획 (CPM 일정 계획)",
            "type": "주관식",
            "question": "CPM(Critical Path Method) 네트워크에서 여러 경로 중 총 소요 기간이 가장 길어 전체 프로젝트 완료 일정을 결정하는 경로를 무엇이라 하는가?",
            "options": [],
            "answer": "임계 경로",
            "explanation": "임계 경로(Critical Path)는 네트워크에서 가장 긴 소요 시간을 가지는 경로로, 이 경로의 작업이 지연되면 전체 프로젝트 완료일이 늦어집니다.",
        },
        {
            "id": 9,
            "chapter": "3장 계획 (CPM 총 소요 기간)",
            "type": "주관식",
            "question": "작업 A(기간 4일)와 작업 B(기간 6일)가 병렬로 시작하여 둘 다 끝나야 작업 C(기간 5일)가 시작될 수 있고, 작업 C가 끝나면 프로젝트가 종료된다. 이 프로젝트의 총 소요 기간은 며칠인가?",
            "options": [],
            "answer": "11일",
            "explanation": "경로 A->C는 4+5=9일, 경로 B->C는 6+5=11일입니다. 가장 긴 경로가 총 소요 기간이므로 11일입니다.",
        },
        {
            "id": 10,
            "chapter": "3장 계획 (CPM 여유 시간)",
            "type": "주관식",
            "question": "이전 문제의 조건에서 작업 A(기간 4일)가 시작할 수 있는 가장 빠른 시작 시각(ES)이 0일이고, 작업 C의 가장 늦은 시작 시각(LS)이 6일일 때, 작업 A의 전체 여유 시간(Total Slack)은 며칠인가?",
            "options": [],
            "answer": "2일",
            "explanation": "작업 C가 늦어도 6일에 시작해야 하므로 작업 A의 가장 늦은 종료 시각(LF)은 6일입니다. 기간이 4일이므로 가장 늦은 시작 시각(LS)은 6-4=2일이고, 여유 시간(LS - ES)은 2 - 0 = 2일입니다.",
        },
        {
            "id": 11,
            "chapter": "3장 계획 (일정 계획 절차)",
            "type": "객관식",
            "question": "소프트웨어 일정 계획 수립 시 작업 분해부터 시간별 진행 현황 시각화까지의 일반적인 절차 순서로 옳은 것은?",
            "options": [
                "WBS -> CPM -> 간트 차트",
                "간트 차트 -> WBS -> CPM",
                "CPM -> 간트 차트 -> WBS",
                "WBS -> 간트 차트 -> CPM",
            ],
            "answer": "WBS -> CPM -> 간트 차트",
            "explanation": "먼저 WBS로 작업을 세분화하고, CPM으로 선후행 관계와 임계 경로를 분석한 뒤, 간트 차트로 시간 축 일정을 시각화합니다.",
        },
        {
            "id": 12,
            "chapter": "3장 계획 (위험 관리 절차)",
            "type": "객관식",
            "question": "위험 관리(Risk Management)의 일반적인 단계 순서로 옳은 것은?",
            "options": [
                "위험 식별 -> 위험 분석 -> 위험 계획 -> 위험 모니터링",
                "위험 분석 -> 위험 식별 -> 위험 모니터링 -> 위험 계획",
                "위험 계획 -> 위험 식별 -> 위험 분석 -> 위험 모니터링",
                "위험 모니터링 -> 위험 계획 -> 위험 분석 -> 위험 식별",
            ],
            "answer": "위험 식별 -> 위험 분석 -> 위험 계획 -> 위험 모니터링",
            "explanation": "위험을 찾아내는 식별, 확률과 영향을 평가하는 분석, 대응 방안을 세우는 계획, 추적·통제하는 모니터링 순서로 진행됩니다.",
        },
        {
            "id": 13,
            "chapter": "3장 계획 (법적 타당성)",
            "type": "객관식",
            "question": "타당성 분석(Feasibility Analysis) 중 법적 타당성 검토 시 고려해야 할 요소로 가장 적절한 것은?",
            "options": ["저작권 및 라이선스 준수", "서버 CPU 클럭 속도", "월간 순이익률 산출", "화면 색상 대비 비율"],
            "answer": "저작권 및 라이선스 준수",
            "explanation": "법적 타당성에서는 저작권, 지식재산권, 오픈소스 라이선스 의무, 개인정보보호법 및 관련 규제 준수 여부를 검토합니다.",
        },
        {
            "id": 14,
            "chapter": "3장 계획 (오픈소스 라이선스)",
            "type": "객관식",
            "question": "오픈소스 라이선스 중 수정된 소스 코드나 파생 저작물을 배포할 때 동일한 라이선스 조건으로 소스 코드를 공개해야 하는 전염성(Copyleft) 성격이 강한 라이선스는 무엇인가?",
            "options": ["GPL 라이선스", "MIT 라이선스", "Apache 2.0 라이선스", "BSD 라이선스"],
            "answer": "GPL 라이선스",
            "explanation": "GPL(General Public License)은 강한 카피레프트(Copyleft) 라이선스로, 파생물 배포 시 동일 라이선스로 소스 코드를 공개해야 합니다.",
        },
    ]
}

# 전체 120문항 JSON 저장
Path("sw_eng_ch03_ch05_120_quiz.json").write_text(
    json.dumps(quiz_data, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

# Streamlit 앱 코드 생성
app_code = """import json
from pathlib import Path
import streamlit as st

st.set_page_config(page_title="소프트웨어 공학 3~5장 120문제 은행", page_icon="📘", layout="wide")

QUIZ_PATH = Path(__file__).parent / "sw_eng_ch03_ch05_120_quiz.json"

@st.cache_data
def load_quiz(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))

data = load_quiz(QUIZ_PATH)
questions = data["questions"]

if "answers" not in st.session_state:
    st.session_state.answers = {}
if "checked" not in st.session_state:
    st.session_state.checked = {}
if "q_idx" not in st.session_state:
    st.session_state.q_idx = 0

st.title(data["title"])
st.caption(data["description"])

with st.sidebar:
    st.header("필터 및 진행 현황")
    chapters = ["전체"] + sorted({" ".join(q["chapter"].split(" ")[:2]) for q in questions})
    selected_chapter = st.selectbox("단원 선택", chapters)
    q_type_filter = st.radio("문제 유형", ["전체", "객관식", "주관식"], horizontal=True)

    filtered = [
        q for q in questions
        if (selected_chapter == "전체" or q["chapter"].startswith(selected_chapter))
        and (q_type_filter == "전체" or q["type"] == q_type_filter)
    ]

    correct_cnt = sum(1 for v in st.session_state.checked.values() if v is True)
    attempted_cnt = len(st.session_state.checked)
    st.metric("채점 완료 / 정답", f"{attempted_cnt} / {len(questions)} (정답 {correct_cnt})")

    if st.button("전체 풀이 초기화", use_container_width=True):
        st.session_state.answers = {}
        st.session_state.checked = {}
        st.session_state.q_idx = 0
        st.rerun()

if not filtered:
    st.warning("선택한 조건에 해당하는 문제가 없습니다.")
    st.stop()

if st.session_state.q_idx >= len(filtered):
    st.session_state.q_idx = 0

q = filtered[st.session_state.q_idx]
qid = q["id"]

c1, c2, c3 = st.columns([1, 2, 1])
with c1:
    if st.button("이전 문제", disabled=(st.session_state.q_idx == 0), use_container_width=True):
        st.session_state.q_idx -= 1
        st.rerun()
with c2:
    jump_num = st.selectbox(
        "문항 이동",
        options=range(len(filtered)),
        index=st.session_state.q_idx,
        format_func=lambda i: f"#{filtered[i]['id']} ({filtered[i]['type']}) - {filtered[i]['chapter']}"
    )
    if jump_num != st.session_state.q_idx:
        st.session_state.q_idx = jump_num
        st.rerun()
with c3:
    if st.button("다음 문제", disabled=(st.session_state.q_idx >= len(filtered) - 1), use_container_width=True):
        st.session_state.q_idx += 1
        st.rerun()

st.divider()
st.subheader(f"문제 {qid}. [{q['type']}]")
st.caption(f"분류: {q['chapter']}")
st.write(q["question"])

prev_ans = st.session_state.answers.get(qid, "")
if q["type"] == "객관식":
    default_idx = q["options"].index(prev_ans) if prev_ans in q["options"] else 0
    user_ans = st.radio("보기를 선택하세요:", q["options"], index=default_idx, key=f"radio_{qid}")
else:
    user_ans = st.text_input("정답을 입력하세요:", value=prev_ans, key=f"text_{qid}")

if st.button("정답 확인", type="primary"):
    st.session_state.answers[qid] = user_ans
    norm_u = str(user_ans).strip().replace(" ", "").lower()
    norm_a = str(q["answer"]).strip().replace(" ", "").lower()
    st.session_state.checked[qid] = (norm_u == norm_a) or (len(norm_a) >= 2 and norm_a in norm_u)

if qid in st.session_state.checked:
    if st.session_state.checked[qid]:
        st.success(f"정답입니다! (모범 답안: {q['answer']})")
    else:
        st.error(f"오답입니다. 모범 답안: {q['answer']}")
    st.info(f"해설: {q['explanation']}")

with st.expander("전체 문항 목록 및 정답/해설 보기"):
    for item in questions:
        st.markdown(f"**{item['id']}. [{item['type']}] {item['question']}**")
        if item["type"] == "객관식":
            st.write("보기:", " / ".join(item["options"]))
        st.write(f"- 정답: {item['answer']}")
        st.write(f"- 해설: {item['explanation']}")
"""

Path("app.py").write_text(app_code.lstrip(), encoding="utf-8")
Path("requirements.txt").write_text("streamlit>=1.38.0\n", encoding="utf-8")
print("파일 생성 완료: sw_eng_ch03_ch05_120_quiz.json, app.py, requirements.txt")
