---
name: nicegui-interaction
description: "Use this skill to launch, interact with, and verify NiceGUI web applications in the browser. Covers starting NiceGUI apps on Windows (handling port conflicts, PYTHONPATH, module execution), navigating pages, interacting with UI elements (buttons, inputs, tabs, modals), verifying responsive/mobile-first styling against Figma design specs, and running end-to-end flow checks. Use when the user asks to 'start the app', 'open in browser', 'test the UI', 'check responsive', 'verify against Figma', 'interact with the page', or 'run end-to-end test'."
---

# NiceGUI Interaction & Verification Skill

## Overview

This skill provides a complete workflow for launching NiceGUI applications, interacting with them in the browser, and verifying UI against Figma design specs with mobile-first responsive checks.

## Project Context

- **Framework**: NiceGUI (Python web UI on FastAPI)
- **Unified Entry Point**: `src/presentation/app.py` — All 6 UCs (UC1, UC3, UC8, UC10, UC14, UC16) — port 8093
- **Legacy Shim Entry Points** (thin wrappers delegating to unified app):
  - `src/presentation/nicegui_app.py`
  - `src/presentation/fulfillment_app.py`
  - `src/presentation/platform_management_app.py`
  - `src/presentation/demo.py`
- **Design Tokens**: Figma SVG exports in `/figma/_png/`, specs in `docs/design-specs/`
- **Mobile-First**: All views use Tailwind responsive classes (`sm:`, `lg:` breakpoints)
- **Theme Design Tokens**: Centralized in `src/presentation/components/ui_components.py` — `Theme` class with all color, spacing, typography, and radius constants

## Phase 1: Launch the Application

### Step 1.1 — Check for Port Conflicts

On Windows, port 8093 may be blocked by system services. Test availability:

```powershell
# Check if port is in use
netstat -ano | findstr :8093
```

If blocked, try alternative ports: 8094, 8095, 8100.

### Step 1.2 — Set PYTHONPATH

NiceGUI apps use absolute imports (`from src.presentation...`). Always set PYTHONPATH to project root:

```powershell
$env:PYTHONPATH = "D:\Github\RAD_FINAL"
```

### Step 1.3 — Launch the App

Run as a module (not as a script):

```powershell
# Unified 6-UC App (recommended)
python -m src.presentation.app

# Legacy shims (all delegate to unified app on port 8093)
python -m src.presentation.nicegui_app
python -m src.presentation.fulfillment_app
python -m src.presentation.platform_management_app
python -m src.presentation.demo
```

**Important**: Run in async/background mode. The app runs indefinitely (`ui.run()`).

### Step 1.4 — Verify Startup

Wait 3-5 seconds, then check terminal output for:
- `Started server process` or `Uvicorn running on`
- `NiceGUI ready to go on http://127.0.0.1:8093`
- No `WinError 10013` (port blocked) or `ModuleNotFoundError`

If port blocked, kill any process on that port and retry, or modify the app's `ui.run(port=XXXX)`.

### Step 1.5 — Handle Port Conflicts in Code

If all standard ports are blocked, temporarily modify the app file:

```python
# In the app file, change:
ui.run(title='...', port=8093, host='127.0.0.1', show=False, storage_secret='...')
# To:
ui.run(title='...', port=8094, host='127.0.0.1', show=False, storage_secret='...')
```

## Phase 2: Browser Interaction

### Step 2.1 — Open Browser Page

Use the browser tool to open the app URL:

```
http://localhost:8093/              # Home page (redirects to /register)
http://localhost:8093/register      # UC1 Registration
http://localhost:8093/checkout      # UC3 Checkout
http://localhost:8093/kitchen       # UC8 Kitchen KDS
http://localhost:8093/shipper       # UC10 Shipper & COD
http://localhost:8093/catalog       # UC14 Brand Catalog
http://localhost:8093/reports       # UC16 Management Reports
http://localhost:8093/login         # Login page
```

### Step 2.2 — Read Page State

Use `read_page` to get the accessibility snapshot. Look for:
- Page title and heading
- Form fields (inputs, selects, buttons)
- Navigation elements (tabs, links, drawer)
- Error messages or loading states

### Step 2.3 — Interact with Elements

Use `type_in_page` and `click` actions:

**Text Input**:
```
type_in_page(text="John Doe", element="Full Name input")
```

**Button Click**:
```
click(element="Submit button")
```

**Select/Dropdown**:
```
click(element="Hub select dropdown")
click(element="HUB-001 option")
```

**Tab Navigation**:
```
click(element="UC #8: Kitchen KDS tab")
```

### Step 2.4 — Wait for State Changes

After interactions, use `read_page` again to verify:
- Form validation messages
- Navigation to next page
- Modal dialogs appearing
- Data updates in tables/lists

## Phase 3: UI Verification Against Figma

### Step 3.1 — Reference Figma Specs

Design specs are documented in:
- `docs/design-specs/UC8_UC10_figma_design_specs.md` — Kitchen KDS & Shipper
- `docs/section4_implementation/` — UI traceability matrices
- `/figma/_png/` — Exported Figma screenshots

### Step 3.2 — Mobile-First Checklist

For each page, verify these responsive patterns:

| Check | Expected Pattern | Tailwind Classes |
|-------|-----------------|------------------|
| Touch targets | Min 48px height | `h-12` on buttons/inputs |
| Mobile stacking | Elements stack vertically on small screens | `flex-wrap`, `w-full sm:w-XX` |
| Grid responsiveness | 1 col → 2 col → 3 col | `grid-cols-1 sm:grid-cols-2 lg:grid-cols-3` |
| Modal width | Full width on mobile, constrained on desktop | `w-full max-w-[580px]` |
| Table dual-layout | Cards on mobile, table on desktop | `lg:hidden` (cards) + `hidden lg:flex` (table) |
| Input widths | Full width on mobile, fixed on desktop | `w-full sm:w-48` |

### Step 3.3 — Color Token Verification

Verify these design tokens are applied via `Theme` class constants:

| Token | Hex | Usage |
|-------|-----|-------|
| PRIMARY | #A33900 | Primary buttons, accents |
| SECONDARY | #006398 | Secondary actions, info |
| SUCCESS | #00855B | Success states, positive actions |
| ERROR | #BA1A1A | Error states, destructive actions |
| PRIMARY_BG | #FFF4ED | Primary background tint |
| SECONDARY_BG | #EFF8FF | Secondary background tint |
| SUCCESS_BG | #ECFDF5 | Success background tint |
| ERROR_BG | #FEF2F2 | Error background tint |
| INPUT_BG | #F0F3FF | Input field backgrounds |
| TEXT_PRIMARY | #111C2D | Primary text |
| BORDER | #D8E3FB | Border color |
| BG_SECONDARY_LIGHT | #E7EEFF | Light secondary background |
| BG_TERTIARY_LIGHT | #DEE8FF | Light tertiary background |
| PRIMARY_LIGHT | #CC4900 | Primary lighter shade |
| SUCCESS_DARK | #006947 | Success darker shade |
| SUCCESS_TEXT | #059669 | Success text color |
| SUCCESS_BORDER | #A7F3D0 | Success border color |
| ERROR_BORDER | #FECACA | Error border color |
| ERROR_DARK | #BA1A1A | Error darker shade |

### Step 3.4 — Responsive Breakpoint Testing

Test at these viewport widths:
- **375px** (iPhone SE) — Mobile portrait
- **414px** (iPhone 12 Pro) — Mobile portrait
- **768px** (iPad) — Tablet
- **1024px** (Desktop) — Desktop
- **1280px** (Large desktop) — Wide desktop

Use Chrome DevTools device toolbar or resize browser window.

## Phase 4: End-to-End Flow Testing

### Flow 1: Customer Registration → Address → Checkout (UC1 → UC3)

1. Navigate to `/register`
2. Fill registration form (name, phone, email)
3. Submit → verify OTP flow
4. Enter OTP → verify redirect to `/checkout` (via session)
5. Select address, voucher, payment method
6. Place order → verify confirmation

### Flow 2: Kitchen KDS → Shipper Delivery (UC8 → UC10)

1. Open unified app at `/kitchen`
2. Verify station grid (4 stations: BROTH, GRILL, FRY, ASSEMBLE)
3. Check ticket queue for each station
4. Click "Start" on a ticket → verify status change
5. Click "Done" → verify ticket moves to staging
6. Navigate to `/shipper`
7. Verify job list and balance card
8. Accept a delivery job → verify status update

### Flow 3: Catalog Management → Reports (UC14 → UC16)

1. Navigate to `/catalog`
2. Verify KPI cards (Total Brands, Active, Inactive)
3. Test search/filter toolbar
4. Click a brand → verify brand detail page
5. Navigate to `/reports`
6. Verify filter toolbar (date range, hub select)
7. Switch between tabs (Sales, Capacity, COD)
8. Verify KPI cards and charts render

## Phase 5: Troubleshooting

### Common Issues

| Issue | Cause | Solution |
|-------|-------|----------|
| `WinError 10013` | Port blocked by Windows | Try different port (8094, 8100) or kill process |
| `ModuleNotFoundError` | PYTHONPATH not set | Set `$env:PYTHONPATH = "D:\Github\RAD_FINAL"` |
| Page not loading | App not started | Check terminal for startup errors |
| Elements not found | Page still loading | Wait 2-3 seconds, retry `read_page` |
| `IllegalStateException` | NiceGUI state issue | Restart the app |
| CSS not applied | Tailwind classes not recognized | Check NiceGUI version, restart app |

### Kill Running App

```powershell
# Find process on port
netstat -ano | findstr :8093
# Kill by PID
taskkill /PID <PID> /F
```

## Quick Reference: App URLs

| Route | UC | Page Class |
|-------|-----|------------|
| `/register` | UC1 | `RegistrationPage` |
| `/checkout` | UC3 | `CheckoutPage` |
| `/kitchen` | UC8 | `KitchenPage` |
| `/shipper` | UC10 | `ShipperPage` |
| `/catalog` | UC14 | `CatalogPage` |
| `/reports` | UC16 | `ReportingPage` |
| `/login` | — | `LoginPage` |
| `/` | — | `HomePage` (redirects) |

## Verification Checklist

After testing, confirm:
- [ ] App starts without errors
- [ ] All pages load correctly
- [ ] Forms accept input and validate
- [ ] Navigation works between pages
- [ ] Tabs switch correctly
- [ ] Modals open and close
- [ ] Tables render data
- [ ] Responsive layout works on mobile (375px)
- [ ] Touch targets are at least 48px
- [ ] Colors match Figma design tokens (via Theme constants)
- [ ] No console errors in browser DevTools