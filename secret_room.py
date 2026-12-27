
from classes.models import Suspect, Evidence, Case


# ==========================================
# 1. SECRET ROOM SUSPECTS
# ==========================================

secret_room_suspects = [

    Suspect(
        1,
        "Professor Adrian Cole",
        "University Historian",
        "👨‍🏫",
        "Adrian has researched the history of the university building for years. He knows about its old architectural plans.",
        "I was examining historical records in my office. I knew about the old room, but I never entered it.",
        "Adrian claims he was working in his office.",
        "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=600"
    ),

    Suspect(
        2,
        "Rebecca Stone",
        "Building Manager",
        "👩‍💼",
        "Rebecca manages the university building and keeps records of maintenance work and restricted areas.",
        "I was checking the building maintenance schedule. I had no reason to enter a hidden room.",
        "Rebecca claims she was inspecting the main hallway.",
        "https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=600"
    ),

    Suspect(
        3,
        "Noah Bennett",
        "Research Assistant",
        "🧑‍🎓",
        "Noah assists the history department and recently helped organize documents about the university's past.",
        "I was sorting research papers in the archive. I never visited the hidden room.",
        "Noah claims he remained in the archive.",
        "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=600"
    ),

    Suspect(
        4,
        "Grace Mitchell",
        "Maintenance Technician",
        "👩‍🔧",
        "Grace handles repairs throughout the old building. She had access to maintenance corridors and knew about the hidden entrance.",
        "I was repairing a light in the basement corridor. I did not remove anything from the hidden room.",
        "Grace claims she was repairing the basement lighting.",
        "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=600"
    )
]


# ==========================================
# 2. SECRET ROOM EVIDENCE
# ==========================================

secret_room_evidence = [

    Evidence(
        1,
        "Hidden Door Discovery",
        "Physical Evidence",
        "A concealed wooden door was discovered behind an old wall panel. The room behind it contained signs of recent activity.",
        "Someone had recently accessed the hidden room.",
        1,
        "Think about who knew the building's maintenance areas."
    ),

    Evidence(
        2,
        "Maintenance Access Record",
        "Digital Evidence",
        "The maintenance access record shows Grace Mitchell entering the basement corridor shortly before the document disappeared.",
        "This record connects Grace with the area containing the hidden entrance.",
        4,
        "Compare the access record with Grace's statement.",
        suspect_id=4
    ),

    Evidence(
        3,
        "Fresh Footprints",
        "Physical Evidence",
        "Fresh footprints were found between the hidden doorway and the basement corridor.",
        "The footprints suggest that someone recently moved between these areas.",
        1,
        "Look at the locations mentioned in the other evidence."
    ),

    Evidence(
        4,
        "Toolbox Photograph",
        "Visual Evidence",
        "A photograph shows a maintenance technician carrying a toolbox near the hidden doorway shortly before the document went missing.",
        "The photograph places maintenance activity near the concealed entrance.",
        2,
        "Compare the photograph with the maintenance access record.",
        suspect_id=4
    )
]


# ==========================================
# 3. SECRET ROOM WITNESSES
# ==========================================

secret_room_witnesses = [

    {
        "name": "Peter Wilson",
        "role": "Night Security Guard",
        "icon": "👮",
        "statement": (
            "I was checking the basement corridor when "
            "I noticed someone near an unusual wooden door."
        ),
        "observation": (
            "Peter confirms unusual activity near the "
            "hidden entrance."
        ),
        "hint": (
            "Compare his statement with the hidden door discovery."
        )
    },

    {
        "name": "Lily Carter",
        "role": "Research Student",
        "icon": "👩‍🎓",
        "statement": (
            "I saw a maintenance technician carrying "
            "a toolbox near the basement corridor."
        ),
        "observation": (
            "Lily's statement supports the photograph "
            "showing maintenance activity."
        ),
        "hint": (
            "Look for evidence that mentions a toolbox."
        )
    },

    {
        "name": "Henry Adams",
        "role": "Cleaning Staff",
        "icon": "🧹",
        "statement": (
            "While cleaning the basement, I noticed "
            "fresh footprints near the old wall panel."
        ),
        "observation": (
            "Henry confirms that someone had recently "
            "visited the hidden doorway."
        ),
        "hint": (
            "Find the physical evidence that matches his observation."
        )
    }
]


# ==========================================
# 4. SECRET ROOM INVESTIGATION TIMELINE
# ==========================================

secret_room_timeline = [

    ("02:00 PM", "🏛️", "Building Inspection",
     "Staff begin a routine inspection of the old university building."),

    ("02:30 PM", "📚", "Historical Document Checked",
     "The important historical document is confirmed inside the hidden room."),

    ("03:00 PM", "🚶", "Staff Movement",
     "University staff continue their regular activities."),

    ("03:20 PM", "🔐", "Maintenance Access",
     "Grace Mitchell's access record appears in the basement corridor."),

    ("03:30 PM", "📸", "Toolbox Photograph",
     "A photograph shows a maintenance technician near the hidden doorway."),

    ("03:45 PM", "👀", "Witness Observation",
     "A student notices unusual activity near the basement corridor."),

    ("04:00 PM", "⚠️", "Document Missing",
     "Staff discover that the historical document has disappeared."),

    ("04:30 PM", "🕵️", "Investigation Begins",
     "The detective begins examining the suspects and collected evidence.")
]


# ==========================================
# 5. CREATE SECRET ROOM CASE OBJECT
# ==========================================

secret_room_case = Case(
    4,
    "The Secret Room",
    "An important historical document has disappeared from a concealed room inside an old university building. Investigate the four suspects, connect the clues and discover who accessed the hidden room.",
    secret_room_suspects,
    secret_room_evidence,
    "Grace Mitchell"
)
