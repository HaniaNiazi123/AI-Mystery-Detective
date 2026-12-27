
from classes.models import Suspect, Evidence, Case


# ==========================================
# 1. GALLERY CASE SUSPECTS
# ==========================================

gallery_suspects = [

    Suspect(
        1,
        "Victor Hayes",
        "Gallery Owner",
        "👨‍💼",
        "Victor owns the gallery and has valuable art collections. He was responsible for organizing the special exhibition.",
        "I was meeting a potential art buyer. I had no reason to remove my own painting.",
        "Victor claims he was in the gallery office.",
        "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=600&q=85"
    ),

    Suspect(
        2,
        "Sophia Bennett",
        "Art Curator",
        "👩‍🎨",
        "Sophia selected the paintings for the exhibition and had permission to handle the artwork.",
        "I was checking the exhibition arrangements. I never removed the painting.",
        "Sophia claims she was arranging paintings in the main hall.",
        "https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=600&q=85"
    ),

    Suspect(
        3,
        "Lucas Reed",
        "Security Officer",
        "🧑‍✈️",
        "Lucas was responsible for monitoring gallery security cameras and controlling access to restricted areas.",
        "I was monitoring the security desk during the exhibition.",
        "Lucas claims he remained at the security station.",
        "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?auto=format&fit=crop&w=600&q=85"
    ),

    Suspect(
        4,
        "Isabella Moore",
        "Restoration Assistant",
        "👩‍🔬",
        "Isabella worked on restoring damaged paintings and had access to the gallery's private restoration room.",
        "I was working in the restoration room. I did not take the painting.",
        "Isabella claims she stayed inside the restoration room.",
        "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=600&q=85"
    )
]


# ==========================================
# 2. GALLERY CASE EVIDENCE
# ==========================================

gallery_evidence = [

    Evidence(
        1,
        "Empty Painting Frame",
        "Physical Evidence",
        "The gallery staff discovered that the famous painting, The Golden Horizon, was missing. Its frame was still hanging on the exhibition wall.",
        "The painting was removed from its original display location.",
        1,
        "Think about who had access to the exhibition area."
    ),

    Evidence(
        2,
        "Restoration Room Access Log",
        "Digital Evidence",
        "The access system recorded Isabella Moore entering the private restoration room shortly before the painting disappeared.",
        "The record places Isabella near an area where artwork could be handled privately.",
        4,
        "Compare the access record with Isabella's statement.",
        suspect_id=4
    ),

    Evidence(
        3,
        "Golden Paint Trace",
        "Scientific Evidence",
        "A small trace of gold-colored restoration paint was found near the side entrance of the gallery.",
        "The paint resembles the material used in the restoration department.",
        1,
        "Consider which department regularly uses restoration materials."
    ),

    Evidence(
        4,
        "Security Camera Snapshot",
        "Visual Evidence",
        "A camera snapshot shows a restoration assistant carrying a large covered frame near the private corridor.",
        "The image connects restoration activity with movement near the restricted corridor.",
        2,
        "Compare the covered frame with the missing painting.",
        suspect_id=4
    )
]


# ==========================================
# 3. GALLERY CASE WITNESSES
# ==========================================

gallery_witnesses = [

    {
        "name": "Daniel Brooks",
        "role": "Gallery Visitor",
        "icon": "🧑",
        "statement": (
            "I was viewing the exhibition when I noticed "
            "someone carrying a large covered object "
            "towards the side corridor."
        ),
        "observation": (
            "Daniel noticed unusual movement near the "
            "gallery's restricted corridor."
        ),
        "hint": (
            "Look for evidence mentioning a covered object."
        )
    },

    {
        "name": "Emily Carter",
        "role": "Gallery Assistant",
        "icon": "👩‍💼",
        "statement": (
            "I saw a restoration assistant near the "
            "side entrance shortly before the painting "
            "was reported missing."
        ),
        "observation": (
            "Emily's statement connects restoration "
            "staff with the side entrance."
        ),
        "hint": (
            "Compare this statement with the security snapshot."
        )
    },

    {
        "name": "Oliver James",
        "role": "Cleaning Staff",
        "icon": "🧹",
        "statement": (
            "While cleaning the corridor, I noticed "
            "some gold-colored paint marks near the "
            "side entrance."
        ),
        "observation": (
            "Oliver confirms that unusual paint traces "
            "were present near the corridor."
        ),
        "hint": (
            "Find the evidence that mentions gold-colored paint."
        )
    }
]


# ==========================================
# 4. GALLERY INVESTIGATION TIMELINE
# ==========================================

gallery_timeline = [

    ("03:00 PM", "🖼️", "Exhibition Preparation",
     "Staff arrange paintings for the special gallery exhibition."),

    ("03:30 PM", "🎨", "Painting Inspected",
     "The Golden Horizon is checked and confirmed on the exhibition wall."),

    ("04:00 PM", "🚶", "Visitors Arrive",
     "Visitors begin exploring the art gallery."),

    ("04:20 PM", "🔐", "Restoration Room Access",
     "Isabella Moore's access record appears in the system."),

    ("04:30 PM", "📸", "Security Snapshot",
     "A camera captures a restoration assistant carrying a covered frame."),

    ("04:40 PM", "👀", "Visitor Observation",
     "A visitor notices unusual movement near the side corridor."),

    ("05:00 PM", "⚠️", "Painting Missing",
     "Gallery staff discover that The Golden Horizon has disappeared."),

    ("05:30 PM", "🕵️", "Investigation Begins",
     "The detective starts examining suspects and collected evidence.")
]


# ==========================================
# 5. CREATE GALLERY CASE OBJECT
# ==========================================

gallery_case = Case(
    3,
    "The Gallery Mystery",
    "A valuable painting named The Golden Horizon has disappeared from a famous art gallery. Investigate the suspects, examine the clues and discover who removed the painting.",
    gallery_suspects,
    gallery_evidence,
    "Isabella Moore"
)
