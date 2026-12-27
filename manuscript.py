
from classes.models import Suspect, Evidence, Case


# ==========================================
# 1. MANUSCRIPT CASE SUSPECTS
# ==========================================

manuscript_suspects = [

    Suspect(
        1,
        "Dr. Robert Hayes",
        "History Professor",
        "👨‍🏫",
        "Robert is a history professor who studied the Royal Chronicles for several weeks. He had special permission to examine the manuscript.",
        "I studied the manuscript earlier, but I did not remove it.",
        "Robert claims he was attending a faculty meeting.",
        "https://i.pravatar.cc/600?img=12"
    ),

    Suspect(
        2,
        "Clara Bennett",
        "Head Librarian",
        "👩‍💼",
        "Clara manages the University Archive and controls access to historical documents.",
        "I was organizing archive records throughout the afternoon.",
        "Clara claims she was working in her office.",
        "https://i.pravatar.cc/600?img=47"
    ),

    Suspect(
        3,
        "Ethan Cole",
        "Research Student",
        "🧑‍🎓",
        "Ethan is a research student who was studying the Royal Chronicles for an academic assignment.",
        "I was working on my research and did not touch the original manuscript.",
        "Ethan claims he was in the reading room.",
        "https://i.pravatar.cc/600?img=14"
    ),

    Suspect(
        4,
        "Olivia Parker",
        "Archive Assistant",
        "👩‍💻",
        "Olivia helped arrange historical documents and prepare exhibition labels. She also had access to the archive storage area.",
        "I was arranging exhibition labels. I never entered the manuscript storage area.",
        "Olivia claims she remained in the exhibition preparation area.",
        "https://i.pravatar.cc/600?img=49"
    )
]


# ==========================================
# 2. MANUSCRIPT CASE EVIDENCE
# ==========================================

manuscript_evidence = [

    Evidence(
        1,
        "Empty Display Case",
        "Physical Evidence",
        "The original display case was found empty. Its protective cover was still present, but the Royal Chronicles manuscript was missing.",
        "The manuscript was removed from its usual display location.",
        1,
        "Think about who could access the display area."
    ),

    Evidence(
        2,
        "Archive Access Log",
        "Digital Evidence",
        "The archive access system recorded Olivia Parker's staff card entering the storage corridor at 05:45 PM.",
        "This record conflicts with Olivia's claim that she remained in the exhibition preparation area.",
        4,
        "Check which staff member was recorded entering the storage corridor.",
        suspect_id=4
    ),

    Evidence(
        3,
        "Torn Paper Fragment",
        "Document Evidence",
        "A small torn fragment of archival wrapping paper was found near the storage entrance. It matched the wrapping material used for the Royal Chronicles.",
        "The fragment suggests that the manuscript was handled near the storage entrance.",
        1,
        "Consider why the original wrapping material was found there."
    ),

    Evidence(
        4,
        "Archive Photograph",
        "Visual Evidence",
        "A photograph taken at 05:50 PM shows an archive assistant carrying a large document folder near the storage corridor.",
        "The photograph supports the access record and provides another clue about activity near the storage area.",
        2,
        "Compare the photograph with the access log.",
        suspect_id=4
    )
]


# ==========================================
# 3. MANUSCRIPT CASE WITNESSES
# ==========================================

manuscript_witnesses = [

    {
        "name": "James Wilson",
        "role": "Security Guard",
        "icon": "👮",
        "statement": (
            "I was monitoring the archive entrance. "
            "I noticed someone entering the storage corridor "
            "during the evening."
        ),
        "observation": (
            "James confirms that someone entered the storage "
            "corridor during the relevant period."
        ),
        "hint": (
            "Compare his observation with the archive access log."
        )
    },

    {
        "name": "Mia Thompson",
        "role": "Research Student",
        "icon": "👩‍🎓",
        "statement": (
            "I noticed an archive assistant carrying a large "
            "document folder near the storage corridor."
        ),
        "observation": (
            "Mia's statement is consistent with the archive "
            "photograph."
        ),
        "hint": (
            "Look for another clue mentioning a document folder."
        )
    },

    {
        "name": "Daniel Foster",
        "role": "Cleaning Staff",
        "icon": "🧹",
        "statement": (
            "While cleaning the hallway, I noticed that "
            "the archive storage door had been left open."
        ),
        "observation": (
            "Daniel confirms that the storage area was not "
            "properly secured."
        ),
        "hint": (
            "Think about how an open storage door could "
            "affect archive security."
        )
    }
]


# ==========================================
# 4. MANUSCRIPT INVESTIGATION TIMELINE
# ==========================================

manuscript_timeline = [

    ("04:30 PM", "🛠️", "Archive Preparation",
     "Staff begin preparing the archive for the historical exhibition."),

    ("05:00 PM", "📜", "Manuscript Checked",
     "The Royal Chronicles is checked and confirmed inside its display."),

    ("05:30 PM", "🚶", "Visitors Arrive",
     "Visitors begin entering the university archive."),

    ("05:45 PM", "🔐", "Archive Access Recorded",
     "Olivia Parker's staff card is recorded near the storage corridor."),

    ("05:50 PM", "📸", "Archive Photograph",
     "A photograph shows an archive assistant carrying a large document folder."),

    ("06:00 PM", "👀", "Witness Observation",
     "A research student notices unusual activity near the storage corridor."),

    ("06:15 PM", "⚠️", "Manuscript Missing",
     "Staff discover that the Royal Chronicles has disappeared."),

    ("06:45 PM", "🕵️", "Investigation Begins",
     "The detective begins examining the suspects and collected evidence.")
]


# ==========================================
# 5. CREATE MANUSCRIPT CASE OBJECT
# ==========================================

manuscript_case = Case(
    2,
    "The Vanished Manuscript",
    "An ancient handwritten manuscript known as the Royal Chronicles has disappeared from the University Archive. Investigate the four suspects, examine the clues and uncover the truth.",
    manuscript_suspects,
    manuscript_evidence,
    "Olivia Parker"
)
