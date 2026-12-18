
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# Create workbook
wb = Workbook()

# Common formatting
header_fill = PatternFill(
    "solid", fgColor="1F4E78"
)

header_font = Font(
    bold=True, color="FFFFFF"
)

def setup_sheet(ws, headers, rows):
    ws.append(headers)

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for row in rows:
        ws.append(row)

    for column in ws.columns:
        max_length = max(
            len(str(cell.value or "")) for cell in column
        )
        ws.column_dimensions[
            get_column_letter(column[0].column)
        ].width = min(max_length + 4, 45)

    ws.freeze_panes = "A2"


# Sheet 1: Lab Inventory
ws = wb.active
ws.title = "Lab Inventory"

setup_sheet(
    ws,
    ["Component", "Technology", "Purpose", "Status"],
    [
        ["Host Machine", "Windows", "Runs VirtualBox", "Existing"],
        ["Virtual Machine", "Kali Linux", "Security testing environment", "Running"],
        ["Virtualization", "VirtualBox", "VM management", "Existing"],
        ["Container Engine", "Docker", "Runs Juice Shop", "Running"],
        ["Target Application", "OWASP Juice Shop", "Authorized practice target", "Running"],
        ["Target Address", "127.0.0.1:3000", "Local application access", "Verified"],
    ]
)

# Sheet 2: Isolation Checks
ws = wb.create_sheet("Isolation Checks")

setup_sheet(
    ws,
    ["Check", "Expected Result", "Observed Result", "Status"],
    [
        ["Docker container", "Running", "Up", "PASS"],
        ["Port binding", "127.0.0.1:3000", "127.0.0.1:3000", "PASS"],
        ["External network isolation", "Isolated", "Not verified", "PENDING"],
        ["VirtualBox adapters", "Documented", "3 adapters reported", "PENDING"],
    ]
)

# Sheet 3: Session Log
ws = wb.create_sheet("Session Log")

setup_sheet(
    ws,
    ["Date", "Activity", "Result"],
    [
        ["2026-12-18", "Docker installation", "Completed"],
        ["2026-12-18", "Juice Shop setup", "Completed"],
        ["2026-12-18", "Port verification", "Completed"],
        ["2026-12-18", "Topology diagram", "Created"],
        ["2026-12-18", "Rules of Engagement", "Drafted"],
    ]
)

# Save workbook
wb.save("lab-record.xlsx")

print("Lab record created successfully!")
print("File: lab-record.xlsx")
print("Sheets: Lab Inventory, Isolation Checks, Session Log")
