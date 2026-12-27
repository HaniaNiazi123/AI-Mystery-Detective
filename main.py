
import streamlit as st
import pandas as pd
import numpy as np

from classes.models import Detective
from classes.investigation_engine import InvestigationEngine

from cases.diamond import (
    diamond_suspects, diamond_evidence,
    diamond_witnesses, diamond_timeline, diamond_case
)
from cases.manuscript import (
    manuscript_suspects, manuscript_evidence,
    manuscript_witnesses, manuscript_timeline, manuscript_case
)
from cases.manuscript_engine import ManuscriptInvestigationEngine

from cases.gallery import (
    gallery_suspects, gallery_evidence,
    gallery_witnesses, gallery_timeline, gallery_case
)
from cases.gallery_engine import GalleryInvestigationEngine

from cases.secret_room import (
    secret_room_suspects, secret_room_evidence,
    secret_room_witnesses, secret_room_timeline, secret_room_case
)
from cases.secret_room_engine import SecretRoomInvestigationEngine


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Mystery Detective",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# 2. CASE DATA CONNECTION
# ==========================================

case_data = {
    1: {
        "case": diamond_case,
        "suspects": diamond_suspects,
        "evidence": diamond_evidence,
        "witnesses": diamond_witnesses,
        "timeline": diamond_timeline,
        "engine": InvestigationEngine,
        "question": "Who do you think took the diamond?",
        "solution": (
            "The established culprit is Emma Wilson. The security record "
            "connects badge E-04 to her, while the witness observation and "
            "visitor's note provide supporting details. Her claimed location "
            "also conflicts with the access record."
        )
    },
    2: {
        "case": manuscript_case,
        "suspects": manuscript_suspects,
        "evidence": manuscript_evidence,
        "witnesses": manuscript_witnesses,
        "timeline": manuscript_timeline,
        "engine": ManuscriptInvestigationEngine,
        "question": "Who do you think took the manuscript?",
        "solution": (
            "The established culprit is Olivia Parker. The archive access "
            "record and photograph connect her with the restricted storage "
            "area. Witness observations and the conflict in her statement "
            "provide additional support."
        )
    },
    3: {
        "case": gallery_case,
        "suspects": gallery_suspects,
        "evidence": gallery_evidence,
        "witnesses": gallery_witnesses,
        "timeline": gallery_timeline,
        "engine": GalleryInvestigationEngine,
        "question": "Who do you think is responsible for the gallery mystery?",
        "solution": (
            "The established culprit is Isabella Moore. The restoration "
            "room access record and security evidence connect her with "
            "the restricted area. Witness observations and the conflict "
            "in her statement provide additional support."
        )
    },
    4: {
        "case": secret_room_case,
        "suspects": secret_room_suspects,
        "evidence": secret_room_evidence,
        "witnesses": secret_room_witnesses,
        "timeline": secret_room_timeline,
        "engine": SecretRoomInvestigationEngine,
        "question": "Who do you think is connected to the secret room?",
        "solution": (
            "The established culprit is Grace Mitchell. The maintenance "
            "access record and toolbox photograph connect her with the "
            "hidden doorway. Witness observations and the conflict in "
            "her statement provide additional support."
        )
    }
}


# ==========================================
# 3. SESSION STATE
# ==========================================

defaults = {
    "page": "home",
    "selected_case": None,
    "analysis_result": None,
    "verdict_submitted": False,
    "verdict_correct": False,
    "detective_score": 0,
    "investigated_evidence": [],
    "investigated_witnesses": [],
    "revealed_hints": [],
    "timeline_reviewed": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def reset_investigation():

    st.session_state.analysis_result = None
    st.session_state.verdict_submitted = False
    st.session_state.verdict_correct = False
    st.session_state.detective_score = 0

    st.session_state.investigated_evidence = []
    st.session_state.investigated_witnesses = []
    st.session_state.revealed_hints = []
    st.session_state.timeline_reviewed = False

    # Remove old widget states for all cases.
    prefixes = (
        "evidence_check_",
        "witness_check_",
        "hint_",
        "witness_hint_",
        "timeline_checkbox_",
        "final_suspect_"
    )

    for key in list(st.session_state.keys()):
        if key.startswith(prefixes):
            del st.session_state[key]


# ==========================================
# 4. CASE DATABASE
# ==========================================

cases = [
    {
        "id": 1,
        "name": "The Missing Diamond",
        "icon": "💎",
        "difficulty": "Easy",
        "location": "Royal Exhibition Hall",
        "description": (
            "A priceless diamond has disappeared from a grand exhibition. "
            "Investigate the suspects and uncover the truth."
        ),
        "image": "https://unsplash.com/photos/ypk__5RJOBM/download?force=true"
    },
    {
        "id": 2,
        "name": "The Vanished Manuscript",
        "icon": "📜",
        "difficulty": "Easy",
        "location": "University Archive",
        "description": (
            "An ancient handwritten manuscript has mysteriously vanished."
        ),
        "image": "https://media.easy-peasy.ai/9a6d2acd-a749-46d5-9b10-7c1148a157be/035cea07-7b10-42ae-b749-0bf4d3911b30.png"
    },
    {
        "id": 3,
        "name": "The Gallery Mystery",
        "icon": "🖼️",
        "difficulty": "Medium",
        "location": "Grand Art Gallery",
        "description": (
            "An original painting has been replaced by a mysterious duplicate."
        ),
        "image": "https://images.unsplash.com/photo-1577083552431-6e5fd01aa342?w=900"
    },
    {
        "id": 4,
        "name": "The Secret Room",
        "icon": "🚪",
        "difficulty": "Hard",
        "location": "Blackwood Mansion",
        "description": (
            "A hidden stone chamber lies behind an unusual doorway."
        ),
        "image": "https://hiddendoorstreet.com/wp-content/uploads/2025/08/Secret-Doors-in-History_-Castles-Palaces-and-Hidden-Tunnels-scaled.jpg"
    }
]


# ==========================================
# 5. CUSTOM DARK THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #080D18;
    color: #F5F0E6;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    color: #D9B66F !important;
    font-family: Georgia, serif;
}

p {
    color: #D1D5DE;
    line-height: 1.6;
}

.stButton > button {
    background-color: #C49A4A;
    color: #101725;
    border: 1px solid #E2C17E;
    border-radius: 8px;
    font-weight: bold;
    min-height: 43px;
}

.stButton > button:hover {
    background-color: #E2C17E;
    color: #101725;
}

hr {
    border-color: #354154;
}

[data-testid="stMetric"] {
    background-color: #151F30;
    padding: 15px;
    border: 1px solid #354154;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #D9B66F;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #111B2B !important;
    border: 1px solid #8A7045 !important;
    border-radius: 12px !important;
}

[data-testid="stVerticalBlockBorderWrapper"] p {
    color: #F5F0E6 !important;
}

[data-testid="stAlert"],
[data-testid="stAlert"] > div {
    background-color: #19263A !important;
    background: #19263A !important;
    border: 1px solid #C49A4A !important;
    border-radius: 10px !important;
}

[data-testid="stAlert"] * {
    color: #F5F0E6 !important;
}

[data-testid="stAlert"] strong {
    color: #D9B66F !important;
}

[data-testid="stAlert"] svg {
    color: #D9B66F !important;
    fill: #D9B66F !important;
}

[data-testid="stExpander"] {
    background-color: #111B2B;
    border: 1px solid #8A7045;
    border-radius: 10px;
}

[data-testid="stExpander"] summary {
    color: #D9B66F !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 6. WEBSITE HEADER
# ==========================================

left, right = st.columns([2, 1])

with left:
    st.markdown("### 🔎 MYSTERY DETECTIVE")

with right:
    st.caption("INTELLIGENT INVESTIGATION SYSTEM")

st.divider()


# ==========================================
# 7. HOME PAGE
# ==========================================

if st.session_state.page == "home":

    st.image(
        "https://miro.medium.com/v2/resize%3Afit%3A1200/1%2AfSg-rEo0P4IJxngYyFQhGw.png",
        use_container_width=True
    )

    st.markdown(
        "<h1 style='text-align:center;'>AI MYSTERY DETECTIVE</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center; font-size:18px;'>"
        "Every Clue Matters. Every Detail Counts.</p>",
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("MYSTERY CASES", "04")

    with col2:
        st.metric("INVESTIGATION", "ACTIVE")

    with col3:
        st.metric("YOUR ROLE", "DETECTIVE")

    st.divider()

    st.header("Welcome, Detective.")

    st.write(
        "Welcome to your investigation headquarters. "
        "Examine evidence, investigate suspects, connect hidden clues "
        "and use intelligent reasoning to uncover the truth."
    )

    st.subheader("YOUR INVESTIGATION TOOLS")

    a, b, c = st.columns(3)

    with a:
        st.markdown("### 🔍 Investigate")
        st.write("Explore crime scenes and collect important clues.")

    with b:
        st.markdown("### 🧠 Analyse")
        st.write("Compare evidence and examine suspect statements.")

    with c:
        st.markdown("### 🏆 Solve")
        st.write("Make your final decision and earn investigation points.")

    st.divider()

    st.header("Your Mission")

    st.write(
        "Four mysterious cases are waiting for a detective. "
        "Are you ready to discover the truth?"
    )

    if st.button("🕵️ START INVESTIGATION", use_container_width=True):
        st.session_state.page = "cases"
        st.rerun()


# ==========================================
# 8. CASE SELECTION PAGE
# ==========================================

elif st.session_state.page == "cases":

    st.title("🗂️ CLASSIFIED CASE FILES")

    st.write("Select a mystery to open its investigation file.")

    st.divider()

    for i in range(0, len(cases), 2):

        col1, col2 = st.columns(2)

        for case_item, column in zip(cases[i:i + 2], [col1, col2]):

            with column:

                st.image(
                    case_item["image"],
                    use_container_width=True
                )

                st.markdown(
                    f"### {case_item['icon']} {case_item['name']}"
                )

                st.caption(
                    f"CASE #{case_item['id']:03d} | "
                    f"{case_item['difficulty'].upper()} | "
                    f"{case_item['location']}"
                )

                st.write(case_item["description"])

                if st.button(
                    "OPEN CASE FILE →",
                    key=f"case_{case_item['id']}",
                    use_container_width=True
                ):

                    reset_investigation()
                    st.session_state.selected_case = case_item
                    st.session_state.page = "investigation"
                    st.rerun()

    st.divider()

    if st.button("← BACK TO HOME"):
        st.session_state.page = "home"
        st.rerun()


# ==========================================
# 9. INVESTIGATION PAGE
# ==========================================

elif st.session_state.page == "investigation":

    selected_case = st.session_state.selected_case

    if selected_case is None:

        st.session_state.page = "cases"
        st.rerun()

    else:

        case_id = selected_case["id"]
        data = case_data[case_id]

        current_case = data["case"]
        suspects = data["suspects"]
        evidence_list = data["evidence"]
        witnesses = data["witnesses"]
        timeline = data["timeline"]

        st.title(f"{selected_case['icon']} {selected_case['name']}")

        st.caption(
            f"CASE #{case_id:03d} | "
            f"{selected_case['difficulty'].upper()}"
        )

        st.image(
            selected_case["image"],
            use_container_width=True
        )

        st.header("CASE BRIEFING")
        st.info(selected_case["description"])

        st.write(
            f"📍 Investigation Location: {selected_case['location']}"
        )

        st.divider()

        # ==================================
        # PROGRESS TRACKING
        # ==================================

        st.header("📊 YOUR INVESTIGATION PROGRESS")

        total_tasks = (
            len(evidence_list)
            + len(witnesses)
            + 3
        )

        completed_tasks = (
            len(st.session_state.investigated_evidence)
            + len(st.session_state.investigated_witnesses)
            + int(st.session_state.timeline_reviewed)
            + int(st.session_state.analysis_result is not None)
            + int(st.session_state.verdict_submitted)
        )

        progress = min(completed_tasks / total_tasks, 1.0)

        st.progress(progress)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "COMPLETED TASKS",
                f"{completed_tasks}/{total_tasks}"
            )

        with col2:
            st.metric(
                "PROGRESS",
                f"{int(progress * 100)}%"
            )

        with col3:
            st.metric(
                "HINTS USED",
                len(st.session_state.revealed_hints)
            )

        st.caption(
            "Investigate all evidence, review witnesses and timeline, "
            "run AI analysis and submit your final verdict."
        )

        st.divider()

        # ==================================
        # SUSPECT PROFILES
        # ==================================

        st.header("🕵️ SUSPECT PROFILES")

        st.write(
            "Examine the backgrounds, statements and alibis "
            "of everyone connected to this case."
        )

        for i in range(0, len(suspects), 2):

            col1, col2 = st.columns(2)

            for suspect, column in zip(
                suspects[i:i + 2],
                [col1, col2]
            ):

                with column:

                    with st.container(border=True):

                        st.image(
                            suspect.image,
                            use_container_width=True
                        )

                        st.markdown(
                            f"### {suspect.icon} {suspect.name}"
                        )

                        st.caption(suspect.role)

                        st.markdown("**BACKGROUND**")
                        st.write(suspect.background)

                        st.markdown("**STATEMENT**")
                        st.write(f'"{suspect.statement}"')

                        st.markdown("**ALIBI**")
                        st.info(suspect.alibi)

        st.divider()

        # ==================================
        # EVIDENCE GALLERY
        # ==================================

        st.header("🔎 EVIDENCE GALLERY")

        st.write(
            "Examine each piece of evidence and mark it as investigated."
        )

        for evidence in evidence_list:

            with st.container(border=True):

                st.markdown(f"### 📁 {evidence.title}")
                st.caption(evidence.evidence_type)

                evidence_key = (
                    f"evidence_check_{case_id}_{evidence.id}"
                )

                evidence_checked = st.checkbox(
                    "Mark as investigated",
                    key=evidence_key
                )

                if evidence_checked:

                    if evidence.id not in st.session_state.investigated_evidence:
                        st.session_state.investigated_evidence.append(
                            evidence.id
                        )

                else:

                    if evidence.id in st.session_state.investigated_evidence:
                        st.session_state.investigated_evidence.remove(
                            evidence.id
                        )

                st.write(evidence.description)

                with st.expander("🔍 Detective's Observation"):
                    st.info(evidence.observation)

                hint_key = f"hint_{case_id}_{evidence.id}"

                if st.button(
                    "💡 REVEAL HINT",
                    key=hint_key
                ):

                    if evidence.id not in st.session_state.revealed_hints:
                        st.session_state.revealed_hints.append(
                            evidence.id
                        )

                if evidence.id in st.session_state.revealed_hints:
                    st.info(f"💡 Hint: {evidence.hint}")

        st.divider()

        # ==================================
        # WITNESS STATEMENTS
        # ==================================

        st.header("🗣️ WITNESS STATEMENTS")

        st.write(
            "Read the witness statements and compare their observations "
            "with the available evidence."
        )

        for index, witness in enumerate(witnesses):

            with st.container(border=True):

                st.markdown(
                    f"### {witness['icon']} {witness['name']}"
                )

                st.caption(witness["role"])

                witness_key = (
                    f"witness_check_{case_id}_{index}"
                )

                witness_checked = st.checkbox(
                    "Mark witness as investigated",
                    key=witness_key
                )

                if witness_checked:

                    if index not in st.session_state.investigated_witnesses:
                        st.session_state.investigated_witnesses.append(
                            index
                        )

                else:

                    if index in st.session_state.investigated_witnesses:
                        st.session_state.investigated_witnesses.remove(
                            index
                        )

                with st.expander("Read Witness Statement"):

                    st.markdown("**Witness Statement**")
                    st.write(f'"{witness["statement"]}"')

                    st.markdown("**Observation**")
                    st.info(witness["observation"])

                with st.expander("💡 Witness Hint"):
                    st.info(witness["hint"])

        st.divider()

        # ==================================
        # INVESTIGATION TIMELINE
        # ==================================

        st.header("🕰️ INVESTIGATION TIMELINE")

        st.write(
            "Follow the events in chronological order "
            "to understand what happened."
        )

        for time, icon, title, description in timeline:

            with st.container(border=True):

                col1, col2 = st.columns([1, 4])

                with col1:
                    st.markdown(f"### {time}")
                    st.markdown(f"## {icon}")

                with col2:
                    st.markdown(f"### {title}")
                    st.write(description)

        st.session_state.timeline_reviewed = st.checkbox(
            "I have reviewed the complete investigation timeline.",
            key=f"timeline_checkbox_{case_id}"
        )

        st.divider()

        # ==================================
        # AI INVESTIGATION ENGINE
        # ==================================

        st.header("🧠 AI INVESTIGATION ENGINE")

        st.write(
            "The investigation engine compares evidence and applies "
            "rule-based reasoning to calculate suspect scores, "
            "rank suspects and identify contradictions."
        )

        if st.button(
            "⚙️ ANALYSE ALL EVIDENCE",
            key=f"analyse_{case_id}",
            use_container_width=True
        ):

            engine_class = data["engine"]
            engine = engine_class(current_case)

            results, highest_score = engine.analyse_evidence()

            st.session_state.analysis_result = {
                "results": results,
                "contradictions": engine.get_contradictions(),
                "explanation": engine.get_explanation()
            }

            st.session_state.verdict_submitted = False
            st.session_state.verdict_correct = False
            st.session_state.detective_score = 0

            st.rerun()

        # ==================================
        # DISPLAY AI RESULTS
        # ==================================

        if st.session_state.analysis_result is not None:

            result = st.session_state.analysis_result

            st.divider()
            st.subheader("📊 SUSPECT RANKING")

            st.write(
                "The system has ranked suspects according "
                "to the evidence matching its investigation rules."
            )

            ranking = result["results"]

            display_df = ranking[["Suspect", "Score"]].copy()
            display_df.index = np.arange(1, len(display_df) + 1)

            st.dataframe(
                display_df,
                use_container_width=True
            )

            st.subheader("📈 Evidence Score Comparison")

            chart_data = ranking.set_index("Suspect")[["Score"]]
            st.bar_chart(chart_data)

            st.divider()
            st.subheader("⚠️ CONTRADICTION DETECTED")

            if result["contradictions"]:

                for contradiction in result["contradictions"]:
                    st.warning(contradiction)

            else:
                st.info("No contradictions detected.")

            st.divider()
            st.subheader("🧠 AI REASONING")

            st.info(result["explanation"])

            st.markdown(
                "**Evidence supporting the top-ranked suspect:**"
            )

            for reason in ranking.iloc[0]["Reasons"]:
                st.write(f"• {reason}")

            st.divider()

            # ==================================
            # FINAL DETECTIVE VERDICT
            # ==================================

            st.header("🏆 FINAL DETECTIVE VERDICT")

            st.write(
                "After reviewing the evidence and AI analysis, "
                "select the person you believe is responsible."
            )

            selected_suspect = st.selectbox(
                data["question"],
                [suspect.name for suspect in suspects],
                key=f"final_suspect_{case_id}"
            )

            if st.button(
                "SUBMIT FINAL VERDICT",
                key=f"submit_verdict_{case_id}",
                use_container_width=True
            ):

                detective = Detective("Player")

                correct = detective.check_verdict(
                    selected_suspect,
                    current_case.culprit
                )

                st.session_state.verdict_submitted = True
                st.session_state.verdict_correct = correct
                st.session_state.detective_score = detective.score

                st.rerun()

            if st.session_state.verdict_submitted:

                if st.session_state.verdict_correct:

                    st.success(
                        "Correct! Excellent detective work. "
                        "You identified the suspect supported "
                        "by the investigation evidence."
                    )

                else:

                    st.error(
                        "Not quite! Your selected suspect does "
                        "not match the established case solution."
                    )

                st.metric(
                    "INVESTIGATION SCORE",
                    f"{st.session_state.detective_score}/100"
                )

                with st.expander("Read the case solution"):
                    st.write(data["solution"])

        st.divider()

        # ==================================
        # PROGRESS SUMMARY
        # ==================================

        st.header("📋 INVESTIGATION CHECKLIST")

        st.write(
            f"Evidence investigated: "
            f"{len(st.session_state.investigated_evidence)}"
            f"/{len(evidence_list)}"
        )

        st.write(
            f"Witnesses investigated: "
            f"{len(st.session_state.investigated_witnesses)}"
            f"/{len(witnesses)}"
        )

        st.write(
            "Timeline reviewed: "
            + (
                "Yes"
                if st.session_state.timeline_reviewed
                else "Not yet"
            )
        )

        st.write(
            "AI analysis: "
            + (
                "Completed"
                if st.session_state.analysis_result is not None
                else "Pending"
            )
        )

        st.write(
            "Final verdict: "
            + (
                "Submitted"
                if st.session_state.verdict_submitted
                else "Pending"
            )
        )

        st.divider()

        if st.button("← BACK TO CASE FILES"):

            st.session_state.page = "cases"
            st.rerun()


# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.caption(
    "AI MYSTERY DETECTIVE | PROGRAMMING FOR AI LAB"
)

st.caption(
    "OBSERVE CAREFULLY • FOLLOW THE EVIDENCE • DISCOVER THE TRUTH"
)
