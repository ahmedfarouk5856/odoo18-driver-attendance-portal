# Employee Attendance Portal

A secure, bilingual (Arabic / English), public-facing attendance portal for **Odoo 18**, built for employees and field staff who do not have Odoo user accounts.

Employees authenticate with their **Employee Code (Badge ID)** and a **4–6 digit PIN**, then check in / check out with one tap. Every punch captures GPS coordinates, timezone, IP address, and browser — all stored natively on `hr.attendance`.

---

## ✨ Features

- 🔐 **PIN-based authentication** — no Odoo user account, no email, no password reset flow. Just Badge ID + PIN.
- 🚫 **No buddy punching** — PIN is re-verified on every single check-in and check-out, with no session memory.
- 📍 **GPS location capture** — latitude/longitude recorded on both check-in and check-out, with a one-tap "Open in Google Maps" link.
- 🌍 **Automatic timezone handling** — converts the employee's local browser time to UTC for storage, and back to local time for display.
- 🌐 **Bilingual UI** — Arabic and English, switchable with a single tap, RTL/LTR aware.
- 📱 **Mobile-first design** — single page, no scrolling, large touch targets, works great on any phone browser.
- 🧩 **Native Odoo integration** — extends `hr.attendance` directly, no separate custom attendance model. Fully visible and reportable from the standard Attendances app.
- 🏷️ **Audit trail** — every portal punch is flagged (`portal_entry`) and stores the employee's IP, browser, and timezone for traceability.

---

## 📦 Requirements

- Odoo **18.0**
- Python package: `pytz` (already included in Odoo's standard dependencies)
- Modules: `hr_attendance`, `portal`, `web`

---

## 🚀 Installation

1. Copy the module folder into your Odoo addons path:
   ```bash
   cp -r field_attendance /path/to/your/addons/
   ```

2. Restart the Odoo service / container:
   ```bash
   docker restart <your_odoo_container>
   ```

3. In Odoo, activate **Developer Mode**, then go to **Apps → Update Apps List**.

4. Search for **"Employee Attendance Portal"** and click **Install**.

---

## ⚙️ Configuration

Each employee needs two fields set on their `hr.employee` record before they can use the portal:

| Odoo Field Label | Technical Field | Purpose                          |
|-------------------|-----------------|-----------------------------------|
| **Badge ID**       | `barcode`        | Used as the portal login "Employee Code" |
| **PIN Code**       | `pin`            | Used as the portal login PIN      |

To set these:

1. Go to **Employees → [select employee] → HR Settings tab**
2. Fill in **Badge ID** and **PIN Code**
3. Save

Repeat for every employee who needs portal access.

---

## 📱 Usage

Employees open the portal at:

```
https://your-odoo-domain.com/attendance/portal
```

1. Enter **Employee Code** (Badge ID)
2. Enter **PIN**
3. Tap **Login**
4. The portal shows their current status (checked in / not checked in)
5. Tap **Check In** or **Check Out** — GPS is captured automatically
6. Tap **Logout** when done (or simply close the page — no session is stored)

> **Note:** GPS only works over **HTTPS**. On `localhost` / plain HTTP, browsers block geolocation by default — this is expected and will work correctly once deployed with SSL (e.g. on Odoo.sh).

---

## 🗂️ Module Structure

```
field_attendance/
├── __init__.py
├── __manifest__.py
├── controllers/
│   ├── __init__.py
│   └── employee_attendance_portal.py   # All portal routes (login, status, check-in, check-out)
├── models/
│   ├── __init__.py
│   └── hr_attendance.py                # GPS + portal tracking fields on hr.attendance
├── security/
│   └── ir.model.access.csv
├── static/
│   └── img/
│       └── company_logo.png
└── views/
    ├── attendance_portal_template.xml     # The portal UI (QWeb + vanilla JS, no framework deps)
    └── hr_attendance_view_inherit.xml     # Backend form view additions (GPS + portal info)
```

---

## 🛡️ Security Notes

- All portal routes use `auth='public'` since employees have no Odoo login — but every write operation is gated behind a **Badge ID + PIN** check performed server-side on every request.
- No session, cookie, or token is issued or stored — this is intentional, so a phone left unlocked cannot be used to check in another employee.
- All database writes use `sudo()` inside the controller, scoped narrowly to `hr.attendance` create/write operations.
- Consider adding rate-limiting (e.g. via a reverse proxy or `odoo.conf` settings) in production to mitigate PIN brute-forcing, since this module does not implement lockout by design (per project requirements).

---

## 🧩 Extending This Module

Some natural next steps if you want to build on this:

- **Hardware integration** — sync data from biometric/fingerprint devices (e.g. ZKTeco) into the same `hr.attendance` model used here.
- **Employee self-service history** — add a "My last 7 days" view inside the portal.
- **Geofencing** — validate that check-in/out GPS coordinates fall within an allowed radius of a worksite.
- **Failed login lockout** — add attempt tracking and temporary lockout if your use case requires stricter security than the current design.

---

## 📄 License

LGPL-3
