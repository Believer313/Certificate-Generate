# =============================================================================
# config.py  —  ALL settings are here. This is the only file you need
#               to edit when customising the certificate layout.
# =============================================================================


# -----------------------------------------------------------------------------
# FILE PATHS
# -----------------------------------------------------------------------------

TEMPLATE_PATH = "template/certificate_template.jpg"   # your certificate image
CSV_PATH      = "input/students.csv"                  # your student data
OUTPUT_DIR    = "output/"                             # where PDFs are saved


# -----------------------------------------------------------------------------
# CSV COLUMN NAMES  —  must exactly match your CSV file headers
# -----------------------------------------------------------------------------

CSV_COLUMNS = {
    "name"   : "student_name",
    "course" : "course",
    "date"   : "date",
    "grade"  : "grade",
}


# -----------------------------------------------------------------------------
# TEXT POSITIONS  —  controls where each field is printed on the certificate
#
#   y          → vertical position in pixels
#                increase = moves text DOWN
#                decrease = moves text UP
#
#   font_size  → size of the text
#
#   color      → text colour in hex  e.g. "#1a1a2e"
#
#   bold       → True or False
#
#   centered   → True  = horizontally centred on the certificate
#                False = use the x value below
#
#   x          → only needed when centered is False
# -----------------------------------------------------------------------------

TEXT_POSITIONS = {

    # Student name — large, centred in the middle of the certificate
    "name": {
        "y"        : 320,
        "font_size": 65,
        "color"    : "#1a1a2e",
        "bold"     : False,
        "centered" : True,
    },

    # Course name — printed below the student name
    "course": {
        "y"        : 420,
        "font_size": 28,
        "color"    : "#2c2c2c",
        "bold"     : False,
        "centered" : True,
    },

    # Date — printed below the course name
    "date": {
        "y"        : 470,
        "font_size": 24,
        "color"    : "#2c2c2c",
        "bold"     : False,
        "centered" : True,
    },

    # Grade — printed on the same line as date but to the right
    "grade": {
        "y"        : 470,
        "font_size": 24,
        "color"    : "#2c2c2c",
        "bold"     : False,
        "centered" : False,
        "x"        : 620,     # ← adjust this to move grade left or right
    },

}


# -----------------------------------------------------------------------------
# FONT PATHS  —  leave empty to use system fonts automatically
# -----------------------------------------------------------------------------

FONT_REGULAR = ""    # e.g. "fonts/OpenSans-Regular.ttf"
FONT_BOLD    = ""    # e.g. "fonts/OpenSans-Bold.ttf"