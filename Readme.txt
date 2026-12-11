SaigonBite — Online Food Delivery Hub Platform (OFDH)
Team F8 | RAD Sem01_2627 | Final Submission

Members:
- Member 1: Nguyen Viet Anh (524H0003) — UC #1 Register Customer & Addresses, UC #3 Place an Order
- Member 2: Huynh Tran Thien Phu (524H0023) — UC #8 Prepare Order (KDS), UC #10 Deliver Order (Shipper & COD)
- Member 3: Pham Nguyen Khanh Dang (524H0006) — UC #14 Manage Brands & Menu, UC #16 Management Reports

Links:
- GitHub Repository: https://github.com/Reason2Code/RAD_FINAL
- Tagged Release: https://github.com/Reason2Code/RAD_FINAL/releases/tag/v0.2.0-sprint2
- UI Prototype Link(s) (Figma / Google Stitch):
    - Member 1 (524H0003): https://www.figma.com/design/oIWcOwQTgogEUGDYUKbMAg/member-1-rad?node-id=0-1&t=bELObR09g0JGRUgk-1
    - Member 2 (524H0023): https://www.figma.com/design/owNt6VYLpUWGcM02kavgE3/member-2-rad?node-id=0-1&t=CahFriFvQzBvxmm9-1
    - Member 3 (524H0006): https://www.figma.com/design/pqTA3B7sqbsJ7bSmfa4WDj/member-3-rad?node-id=0-1&t=snMsNKMWfeMbSCaW-1
- Demo Video Link (Google Drive): [INSERT GOOGLE DRIVE VIDEO LINK HERE]

Model Source Files (in GitHub Repository):
- Use Case Models, Diagrams & Design Artefacts: use-cases/UC1_RegisterCustomer/, use-cases/UC3_PlaceOrder/, use-cases/UC8_PrepareOrder_KDS/, use-cases/UC10_DeliverOrder_COD/, use-cases/UC14_ManageBrandsCatalog/, use-cases/UC16_ProduceManagementReports/
- Source Code (4-Layer Architecture): src/presentation/, src/controllers/, src/domain/, src/data_access/
- Automated Post-Condition Tests: tests/

Setup & Run Instructions (Windows / macOS / Linux):
1. Create a Python 3.11+ virtual environment and install dependencies:
   python -m venv .venv
   # Windows PowerShell: .\.venv\Scripts\Activate.ps1
   # macOS/Linux:        source .venv/bin/activate
   pip install nicegui pytest

2. Initialize the unified SQLite database (all 14 tables across 6 use cases):
   python src/data_access/sql/init_customer_order_db.py

3. Run the full automated post-condition test suite (95 tests):
   pytest tests/ -v

4. Launch the unified SaigonBite NiceGUI Web Application:
   python -m src.presentation.app
   Open http://localhost:8080 in your browser.
   - Demo Login Account: Phone = 0901234567 | Password = demo123 (or click "Quick Demo Sign-In" on /login)
   - Routes: /, /login, /register, /menu, /addresses, /checkout, /kitchen, /shipper, /catalog, /reports, /track/<order_id>
