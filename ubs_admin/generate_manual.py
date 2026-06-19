from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
import sys

doc = Document()

# ── Page margins ──────────────────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin   = Cm(2.8)
    section.right_margin  = Cm(2.8)

# ── Helpers ───────────────────────────────────────────────────────────────────
DARK_GREEN  = RGBColor(0x1B, 0x5E, 0x20)
MID_GREEN   = RGBColor(0x2E, 0x7D, 0x32)
GOLD        = RGBColor(0xF9, 0xA8, 0x25)
DARK_GRAY   = RGBColor(0x37, 0x47, 0x4F)
LIGHT_GRAY  = RGBColor(0xEC, 0xEF, 0xF1)
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
BLACK       = RGBColor(0x00, 0x00, 0x00)

def set_cell_bg(cell, hex_color):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  hex_color)
    tcPr.append(shd)

def cell_border(cell):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for side in ('top','left','bottom','right'):
        border = OxmlElement(f'w:{side}')
        border.set(qn('w:val'),   'single')
        border.set(qn('w:sz'),    '4')
        border.set(qn('w:space'), '0')
        border.set(qn('w:color'), 'CCCCCC')
        tcBorders.append(border)
    tcPr.append(tcBorders)

def heading(text, level=1, color=DARK_GREEN):
    p    = doc.add_paragraph()
    run  = p.add_run(text)
    run.bold      = True
    run.font.size = Pt(16 if level == 1 else 13 if level == 2 else 11)
    run.font.color.rgb = color
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after  = Pt(4)
    return p

def body(text, bold=False, italic=False, color=DARK_GRAY):
    p   = doc.add_paragraph()
    run = p.add_run(text)
    run.bold           = bold
    run.italic         = italic
    run.font.size      = Pt(10.5)
    run.font.color.rgb = color
    p.paragraph_format.space_after = Pt(4)
    return p

def callout(text, label="NOTE"):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent  = Cm(0.8)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after  = Pt(6)
    run1 = p.add_run(f"{label}: ")
    run1.bold            = True
    run1.font.color.rgb  = GOLD
    run1.font.size       = Pt(10)
    run2 = p.add_run(text)
    run2.italic          = True
    run2.font.color.rgb  = DARK_GRAY
    run2.font.size       = Pt(10)

def add_table(headers, rows, header_color="1B5E20"):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = 'Table Grid'
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    # header row
    hdr = tbl.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        set_cell_bg(cell, header_color)
        run = cell.paragraphs[0].add_run(h)
        run.bold            = True
        run.font.color.rgb  = WHITE
        run.font.size       = Pt(10)
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
    # data rows
    for ri, row in enumerate(rows):
        tr = tbl.rows[ri + 1]
        bg = "FFFFFF" if ri % 2 == 0 else "F5F5F5"
        for ci, val in enumerate(row):
            cell = tr.cells[ci]
            set_cell_bg(cell, bg)
            cell_border(cell)
            run = cell.paragraphs[0].add_run(str(val))
            run.font.size      = Pt(10)
            run.font.color.rgb = DARK_GRAY
    doc.add_paragraph()
    return tbl

def screenshot_placeholder(label):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after  = Pt(8)
    run = p.add_run(f"[ SCREENSHOT: {label} ]")
    run.bold            = True
    run.font.color.rgb  = RGBColor(0x99, 0x99, 0x99)
    run.font.size       = Pt(10)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER

def insert_image(path, label, width=Inches(5.8)):
    if path and os.path.exists(path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(path, width=width)
        cap = doc.add_paragraph(f"Figure: {label}")
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cap.runs[0].italic     = True
        cap.runs[0].font.size  = Pt(9)
        cap.runs[0].font.color.rgb = RGBColor(0x75, 0x75, 0x75)
    else:
        screenshot_placeholder(label)

# ── SCREENSHOTS (update paths if images are available) ──────────────────────
SCREENSHOTS = {
    "ubs_login":        os.environ.get("IMG_UBS_LOGIN",        ""),
    "identity_portal":  os.environ.get("IMG_IDENTITY_PORTAL",  ""),
    "dashboard":        os.environ.get("IMG_DASHBOARD",        ""),
}

# ══════════════════════════════════════════════════════════════════════════════
# COVER PAGE
# ══════════════════════════════════════════════════════════════════════════════
doc.add_paragraph()
doc.add_paragraph()

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run("UNIVERSAL BILLING SYSTEM")
r.bold           = True
r.font.size      = Pt(22)
r.font.color.rgb = DARK_GREEN

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = sub.add_run("UBS Admin Portal")
r2.font.size      = Pt(18)
r2.font.color.rgb = MID_GREEN
r2.bold           = True

doc.add_paragraph()
line = doc.add_paragraph("─" * 60)
line.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()
mantype = doc.add_paragraph()
mantype.alignment = WD_ALIGN_PARAGRAPH.CENTER
r3 = mantype.add_run("Technical User Manual")
r3.font.size      = Pt(14)
r3.font.color.rgb = DARK_GRAY
r3.bold           = True

doc.add_paragraph()
doc.add_paragraph()

meta_data = [
    ("Document Version:", "1.0"),
    ("Classification:",   "Internal – Technical Staff"),
    ("Date:",             "June 2026"),
    ("Issued By:",        "Ministry of Finance — United Republic of Tanzania"),
]
for label, value in meta_data:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rl = p.add_run(f"{label}  ")
    rl.bold           = True
    rl.font.size      = Pt(10.5)
    rl.font.color.rgb = DARK_GRAY
    rv = p.add_run(value)
    rv.font.size      = Pt(10.5)
    rv.font.color.rgb = DARK_GRAY

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# TABLE OF CONTENTS (static)
# ══════════════════════════════════════════════════════════════════════════════
heading("Table of Contents", 1)
toc_items = [
    ("1.", "Introduction"),
    ("2.", "System Architecture Overview"),
    ("3.", "Accessing the UBS Admin Portal"),
    ("   3.1", "UBS Login Page"),
    ("   3.2", "Identity Portal Authentication"),
    ("4.", "Institution Dashboard"),
    ("   4.1", "Dashboard Overview"),
    ("   4.2", "Summary Metrics"),
    ("   4.3", "Manage Section"),
    ("   4.4", "Scope Hierarchy"),
    ("5.", "Organisation Onboarding"),
    ("6.", "User Management"),
    ("7.", "Service Providers (SPs)"),
    ("8.", "Theme Editor"),
    ("9.", "Settings"),
    ("10.", "Appendix"),
]
for num, title_text in toc_items:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    rn = p.add_run(f"{num}  ")
    rn.bold           = True
    rn.font.size      = Pt(10.5)
    rn.font.color.rgb = DARK_GREEN
    rt = p.add_run(title_text)
    rt.font.size      = Pt(10.5)
    rt.font.color.rgb = DARK_GRAY

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — INTRODUCTION
# ══════════════════════════════════════════════════════════════════════════════
heading("1. Introduction")
heading("1.1 Purpose", 2)
body(
    "This document is a comprehensive technical reference for personnel responsible for "
    "administering the UBS Admin Portal — the administrative interface of the Universal "
    "Billing System (UBS) of the United Republic of Tanzania. It covers system access, "
    "organisation onboarding, environment setup, user management, service provider "
    "configuration, and workflow management."
)
doc.add_paragraph()
add_table(
    ["Audience", "Responsibilities"],
    [
        ["UBS Administrators",       "Onboarding organisations and provisioning institutional environments"],
        ["Institution Administrators","Managing users, roles, service providers, and operations within their environment"],
        ["Technical Support Staff",   "Troubleshooting, platform maintenance, and system configuration"],
    ]
)

heading("1.2 System Description", 2)
body("The Universal Billing System (UBS) enables government institutions to:")
for item in [
    "Automate Government Workflows — Capture and digitise institutional business processes using BPMN workflows and decision engines.",
    "GePG Integration — Perform seamless billing, payment processing, and receipt generation via the Government e-Payment Gateway.",
    "Multi-Institution Support — Serve multiple institutions, service providers, and collection centres from a single unified platform.",
]:
    p = doc.add_paragraph(style='List Bullet')
    run = p.add_run(item)
    run.font.size      = Pt(10.5)
    run.font.color.rgb = DARK_GRAY

heading("1.3 Related Systems", 2)
add_table(
    ["System", "Role"],
    [
        ["Identity Portal",     "Central identity provider (Ministry of Finance) for all user creation and SSO authentication"],
        ["UBS Admin Portal",    "Organisation onboarding and institutional environment provisioning"],
        ["Institution Environment", "Operational workspace used by institution administrators post-onboarding"],
        ["GePG",               "Government e-Payment Gateway for billing and payment collection"],
    ]
)

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — ARCHITECTURE
# ══════════════════════════════════════════════════════════════════════════════
heading("2. System Architecture Overview")
body(
    "The UBS Admin Portal operates within a two-tier administrative model, with centralised "
    "identity management provided by the Identity Portal (Ministry of Finance)."
)
# ASCII diagram in a mono block
p = doc.add_paragraph()
p.paragraph_format.left_indent = Cm(1)
run = p.add_run(
    "┌──────────────────────────────────────────┐\n"
    "│           Identity Portal                │\n"
    "│  Ministry of Finance — Tanzania          │\n"
    "│  (User Creation & SSO Authentication)    │\n"
    "└─────────────────┬────────────────────────┘\n"
    "                  │  SSO Redirect\n"
    "                  ▼\n"
    "┌──────────────────────────────────────────┐\n"
    "│         UBS Admin Portal                 │\n"
    "│  Universal Billing System                │\n"
    "│  (Onboarding & Environment Provisioning) │\n"
    "└──────┬──────────┬────────────┬───────────┘\n"
    "       ▼          ▼            ▼\n"
    " ┌──────────┐ ┌─────────┐ ┌──────────────┐\n"
    " │Institution│ │Service  │ │  Collection  │\n"
    " │Dashboard │ │Providers│ │   Centres    │\n"
    " └──────────┘ └─────────┘ └──────────────┘"
)
run.font.name      = 'Courier New'
run.font.size      = Pt(9)
run.font.color.rgb = DARK_GRAY

doc.add_paragraph()
callout(
    "All user identities are centrally managed on the Identity Portal. "
    "The UBS Admin Portal authenticates users via SSO and does not manage credentials directly."
)

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3 — ACCESS & LOGIN
# ══════════════════════════════════════════════════════════════════════════════
heading("3. Accessing the UBS Admin Portal")
heading("3.1 UBS Login Page", 2)
body("URL:  http://<server-address>:8080/login", bold=True)
body(
    "Upon navigating to the portal URL, users are presented with the UBS landing page. "
    "The page is divided into two panels:"
)
add_table(
    ["Panel", "Description"],
    [
        ["Left Panel",  "System overview — highlights Workflow Automation, GePG Integration, and Multi-Institution capabilities"],
        ["Right Panel", "Sign-in panel displaying the Tanzania coat of arms, system name (UBS — Universal Billing System), and the authentication button"],
    ]
)
body("To initiate login:")
for step in [
    "Navigate to the UBS Admin Portal URL in a supported web browser.",
    "On the right panel, click \"Continue with Identity Portal\".",
    "The system redirects to the Identity Portal for SSO authentication.",
]:
    p = doc.add_paragraph(style='List Number')
    run = p.add_run(step)
    run.font.size      = Pt(10.5)
    run.font.color.rgb = DARK_GRAY

doc.add_paragraph()
insert_image(SCREENSHOTS["ubs_login"], "UBS Admin Portal — Login Page")

callout(
    "The portal uses 256-bit TLS encryption and government-grade security. "
    "No credentials are entered on the UBS login page itself — authentication is "
    "handled exclusively by the Identity Portal.",
    label="SECURITY"
)

heading("3.2 Identity Portal Authentication", 2)
body(
    "Upon clicking \"Continue with Identity Portal\", the user is redirected to the Identity Portal — "
    "the central SSO service operated by the Ministry of Finance."
)
body("URL format:  http://<identity-server>:8081/login?sso_session=<session-token>", bold=True)
doc.add_paragraph()
add_table(
    ["Step", "Action"],
    [
        ["1", "Enter your government-issued Username (e.g., firstname.lastname)"],
        ["2", "Enter your Password"],
        ["3", "Click \"SIGN IN\""],
        ["4", "Upon successful authentication, the system redirects back to the UBS Admin Portal"],
    ]
)
doc.add_paragraph()
insert_image(SCREENSHOTS["identity_portal"], "Identity Portal — Sign In Page")

heading("Password Recovery", 3 if hasattr(doc, '_part') else 2)
body(
    "If a user has forgotten their password, click \"Forgot your password?\" on the Identity Portal "
    "login page. Password reset requests are managed by the Identity Portal administrator."
)
callout(
    "User accounts are created and managed exclusively on the Identity Portal by authorised "
    "administrators. Users cannot self-register. Contact the Identity Portal administrator "
    "to create new accounts or reset credentials."
)

heading("Common Authentication Issues", 2)
add_table(
    ["Issue", "Probable Cause", "Resolution"],
    [
        ["Invalid credentials error",     "Incorrect username or password",         "Verify username format; use Forgot your password if needed"],
        ["Account not found",             "Account not created on Identity Portal",  "Contact Identity Portal administrator"],
        ["Redirect failure",              "Network or session timeout",              "Clear browser cache and retry"],
        ["Access denied after login",     "Insufficient role assigned",             "Contact UBS Administrator to verify role assignment"],
    ]
)

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 4 — DASHBOARD
# ══════════════════════════════════════════════════════════════════════════════
heading("4. Institution Dashboard")
heading("4.1 Dashboard Overview", 2)
body(
    "Upon successful login, the institution administrator is presented with the Institution Dashboard — "
    "the central management interface for their provisioned organisation."
)
insert_image(SCREENSHOTS["dashboard"], "Institution Dashboard — Ministry of Agriculture")

add_table(
    ["Element", "Description"],
    [
        ["Left Sidebar",  "Primary navigation — Dashboard, User Management, Theme Editor, Service Providers, Settings"],
        ["Top Bar",       "Displays the active institution name and logged-in user initials"],
        ["Breadcrumb",    "Home > Dashboard — indicates current location within the portal"],
        ["Header Banner", "Displays institution name, code, vote number, status, and registered address"],
    ]
)

heading("4.2 Summary Metrics", 2)
body(
    "The dashboard displays four summary metric cards providing a real-time overview of the "
    "institution's environment:"
)
add_table(
    ["Metric", "Description"],
    [
        ["USERS", "Total number of users created within this institution's environment"],
        ["ROLES", "Total number of roles configured for this institution"],
        ["SPS",   "Total number of Service Providers registered under this institution"],
        ["CCS",   "Total number of Collection Centres registered under this institution"],
    ]
)

heading("4.3 Manage Section", 2)
body("The Manage section provides quick-access shortcuts to institution-level features:")
add_table(
    ["Module", "Description"],
    [
        ["Service Providers", "Manage Service Providers registered under this institution"],
        ["User Management",   "Manage users, roles, and permissions for this institution"],
        ["Theme Editor",      "Customise the visual look and feel of the institution's portal"],
        ["Exchange Rates",    "Read-only view of exchange rates configured across Service Providers"],
    ]
)

heading("4.4 Scope Hierarchy", 2)
body(
    "The Scope Hierarchy table at the bottom of the dashboard provides a structured overview of "
    "the institution's entire service delivery hierarchy."
)
add_table(
    ["Column", "Description"],
    [
        ["Service Provider",  "Name and code of each registered Service Provider"],
        ["Status",            "Current status of the SP (ACTIVE / INACTIVE)"],
        ["Sub-SPs",           "Number of Sub-Service Providers under each SP"],
        ["Collection Centres","Number of Collection Centres under each SP"],
        ["Created",           "Date the SP was registered"],
    ]
)
callout(
    "The Scope Hierarchy is a read-only overview. To manage individual Service Providers, "
    "navigate to Service Providers via the sidebar or the Manage section."
)

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 5 — ONBOARDING
# ══════════════════════════════════════════════════════════════════════════════
heading("5. Organisation Onboarding")
heading("5.1 Overview", 2)
body(
    "Organisation onboarding is performed exclusively by the UBS Administrator. This process "
    "provisions a dedicated environment for an institution, which the institution administrator "
    "subsequently uses to manage their operations."
)

heading("5.2 Onboarding Prerequisites", 2)
add_table(
    ["Prerequisite", "Responsible Party"],
    [
        ["Institution administrator account exists on the Identity Portal", "Identity Portal Administrator"],
        ["Organisation details are verified and approved",                  "UBS Administrator"],
        ["Required roles have been assigned on the Identity Portal",         "Identity Portal Administrator"],
    ]
)

heading("5.3 High-Level Onboarding Steps", 2)
for step in [
    "Log in to the UBS Admin Portal using Identity Portal credentials.",
    "Navigate to the Organisation Onboarding module.",
    "Create a new Organisation — enter organisation details and configuration parameters.",
    "Assign the Institution Administrator — link the pre-created Identity Portal account to the organisation.",
    "Provision the Environment — the system generates the institution's dedicated workspace.",
    "Verify the setup — confirm the institution administrator can access their environment.",
]:
    p = doc.add_paragraph(style='List Number')
    run = p.add_run(step)
    run.font.size      = Pt(10.5)
    run.font.color.rgb = DARK_GRAY

callout("Detailed step-by-step screens will be documented as additional screenshots are provided.")

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# SECTIONS 6–9 — PLACEHOLDERS
# ══════════════════════════════════════════════════════════════════════════════
for sec_title in [
    "6. User Management",
    "7. Service Providers (SPs)",
    "8. Theme Editor",
    "9. Settings",
]:
    heading(sec_title)
    body("Detailed documentation for this section will be added as screenshots are provided.")
    screenshot_placeholder(f"{sec_title} — Screenshot")
    doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 10 — APPENDIX
# ══════════════════════════════════════════════════════════════════════════════
heading("10. Appendix")
heading("10.1 Glossary", 2)
add_table(
    ["Term", "Definition"],
    [
        ["UBS",                  "Universal Billing System — the unified government billing and workflow platform"],
        ["UBS Administrator",    "Top-level administrator responsible for organisation onboarding"],
        ["Institution Administrator", "Administrator managing a specific organisation's environment"],
        ["Identity Portal",      "Central identity and SSO authentication platform (Ministry of Finance)"],
        ["SSO",                  "Single Sign-On — one set of credentials to access multiple systems"],
        ["GePG",                 "Government e-Payment Gateway — government payment processing infrastructure"],
        ["SP",                   "Service Provider — a service delivery entity under an institution"],
        ["Sub-SP",               "Sub-Service Provider — nested under a parent SP"],
        ["CC / CCS",             "Collection Centre(s) — points for payment or service collection"],
        ["Vote Number",          "Government budget classification number assigned to each institution"],
        ["BPMN",                 "Business Process Model and Notation — standard for workflow automation"],
        ["Organisation Onboarding", "Process of provisioning a new institutional environment on UBS Admin Portal"],
    ]
)

heading("10.2 Document Control", 2)
add_table(
    ["Version", "Date", "Author", "Notes"],
    [
        ["1.0", "June 2026", "UBS Technical Team", "Initial draft — Login flow and Dashboard documented"],
    ]
)

doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("This document is confidential and intended for authorised technical personnel only.")
r.italic          = True
r.font.size       = Pt(9)
r.font.color.rgb  = RGBColor(0x90, 0x90, 0x90)

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p2.add_run("© 2026 Ministry of Finance — United Republic of Tanzania")
r2.italic         = True
r2.font.size      = Pt(9)
r2.font.color.rgb = RGBColor(0x90, 0x90, 0x90)

# ── Save ──────────────────────────────────────────────────────────────────────
out_path = "/home/user/ubsadmin/ubs_admin/UBS_Admin_Portal_Technical_User_Manual.docx"
doc.save(out_path)
print(f"Saved: {out_path}")
