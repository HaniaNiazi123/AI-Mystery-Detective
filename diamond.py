
from classes.models import Suspect, Evidence, Case


# ==========================================
# 1. DIAMOND CASE SUSPECTS
# ==========================================

diamond_suspects = [

    Suspect(
        1,
        "Alex Morgan",
        "Exhibition Manager",
        "👨‍💼",
        "Alex manages the Royal Exhibition Hall and organized the diamond exhibition.",
        "I checked the exhibition arrangements before the event.",
        "Alex claims he was in the administration office.",
        "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=600"
    ),

    Suspect(
        2,
        "Sarah Blake",
        "Security Officer",
        "👮‍♀️",
        "Sarah is responsible for security and visitor access.",
        "I was monitoring the exhibition area.",
        "Sarah claims she was checking the security desk.",
        "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=600"
    ),

    Suspect(
        3,
        "Daniel Reed",
        "Diamond Historian",
        "🧑‍🏫",
        "Daniel is a diamond historian invited as an exhibition expert.",
        "I examined the diamond earlier and left afterward.",
        "Daniel claims he was in the visitors' lounge.",
        "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=600"
    ),

    Suspect(
        4,
        "Emma Wilson",
        "Event Assistant",
        "👩‍💼",
        "Emma helped prepare the hall and organize event documents. She was assigned employee badge E-04.",
        "I helped prepare the exhibition. I did not touch the display.",
        "Emma claims she was organizing documents in the preparation room.",
        "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=600"
    )
]


# ==========================================
# 2. DIAMOND CASE EVIDENCE
# ==========================================

diamond_evidence = [

    Evidence(
        1,
        "Broken Display Lock",
        "Physical Evidence",
        "The glass display case was found unlocked and its locking mechanism showed signs of damage.",
        "The display was not in its normal secured condition.",
        1,
        "Think about why the display lock was not secured."
    ),

    Evidence(
        2,
        "Security Access Record",
        "Digital Evidence",
        "The security system recorded employee badge E-04 accessing the exhibition display area at 06:20 PM. This badge was assigned to Emma Wilson.",
        "This creates a possible contradiction with Emma's claim that she was in the preparation room.",
        4,
        "Check which employee was assigned badge E-04.",
        suspect_id=4
    ),

    Evidence(
        3,
        "Exhibition Hall Photograph",
        "Visual Evidence",
        "A photograph taken at 06:15 PM shows the diamond inside its display case. A later inspection at 06:25 PM found the diamond missing.",
        "The disappearance occurred within the period between the two observations.",
        1,
        "Compare the photograph time with the time the diamond was discovered missing."
    ),

    Evidence(
        4,
        "Visitor's Forgotten Note",
        "Document Evidence",
        "A handwritten note found near the entrance says: 'I noticed an employee carrying a blue event folder near the display after 06:20 PM.'",
        "The note provides another detail that can be compared with witness observations.",
        2,
        "Look for another statement that mentions a blue folder.",
        suspect_id=4
    )
]


# ==========================================
# 3. WITNESS DATABASE
# ==========================================

diamond_witnesses = [

    {
        "name": "Olivia Carter",
        "role": "Exhibition Visitor",
        "icon": "👩",
        "statement": (
            "I visited the exhibition and remember seeing "
            "the diamond inside its display case."
        ),
        "observation": (
            "Olivia confirms that the diamond was present "
            "during her visit."
        ),
        "hint": (
            "Her statement helps establish that the diamond "
            "was present during the exhibition."
        )
    },

    {
        "name": "Michael Brown",
        "role": "Maintenance Technician",
        "icon": "👨‍🔧",
        "statement": (
            "I was checking the lighting system. Around 06:20 PM, "
            "I noticed an employee carrying a blue event folder "
            "near the diamond display."
        ),
        "observation": (
            "Michael's observation is consistent with the detail "
            "mentioned in the visitor's note."
        ),
        "hint": (
            "Compare his observation with the visitor's "
            "forgotten note."
        )
    },

    {
        "name": "Sophia Green",
        "role": "Reception Assistant",
        "icon": "👩‍💼",
        "statement": (
            "I was working near the main entrance. "
            "I noticed visitors leaving the exhibition hall."
        ),
        "observation": (
            "Sophia can help establish general visitor movement "
            "but did not continuously observe the display."
        ),
        "hint": (
            "Her statement gives general information "
            "about visitors leaving the hall."
        )
    }
]


# ==========================================
# 4. INVESTIGATION TIMELINE
# ==========================================

diamond_timeline = [

    ("05:00 PM", "🛠️", "Exhibition Preparation",
     "Staff begin preparing the exhibition hall."),

    ("05:30 PM", "💎", "Diamond Display Checked",
     "The diamond is checked before visitors arrive."),

    ("06:00 PM", "🚶", "Visitors Arrive",
     "Visitors begin entering the exhibition hall."),

    ("06:15 PM", "📸", "Photograph Taken",
     "A photograph confirms the diamond is still present."),

    ("06:20 PM", "📋", "Security Access Recorded",
     "Employee badge E-04 is recorded near the display."),

    ("06:25 PM", "⚠️", "Diamond Found Missing",
     "A later inspection finds the display without the diamond."),

    ("07:15 PM", "🕵️", "Investigation Begins",
     "The detective begins examining the collected evidence.")
]


# ==========================================
# 5. CREATE DIAMOND CASE OBJECT
# ==========================================

diamond_case = Case(
    1,
    "The Missing Diamond",
    "A priceless diamond has disappeared.",
    diamond_suspects,
    diamond_evidence,
    "Emma Wilson"
)
