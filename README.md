<!-- ===== ANIMATED TWINKLING WAVE HEADER ===== -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:020617,35:0F172A,70:0369A1,100:06B6D4&height=230&section=header&text=GST%20Billing%20System&fontSize=44&fontColor=F8FAFC&fontAlignY=38&desc=Smart%20Billing%20%E2%80%A2%20Inventory%20%E2%80%A2%20GST%20Engine%20%E2%80%A2%20Analytics&descAlignY=62&descSize=18&animation=twinkling" width="100%" />
</p>

<!-- ===== PRIMARY TYPING ANIMATION ===== -->
<p align="center">
  <a href="https://github.com/anshusingh-56/gst-billing-system">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=700&size=22&duration=2400&pause=700&color=38BDF8&center=true&vCenter=true&repeat=true&width=760&lines=%E2%9A%A1+Python+%2B+SQLite+Powered+Billing+Engine;%F0%9F%A7%BE+Auto+CGST+%2B+SGST+%26+IGST+Calculation;%F0%9F%94%90+RBAC+Login+(Admin+%7C+Cashier)+%2B+SHA-256;%F0%9F%93%8A+Matplotlib+Charts+%26+CSV%2FJSON+Exports" alt="Typing Animation" />
  </a>
</p>

<!-- ===== LIVE BADGES ===== -->
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge" />
  <img src="https://img.shields.io/github/repo-size/anshusingh-56/gst-billing-system?style=for-the-badge&color=0EA5E9" />
  <img src="https://img.shields.io/github/last-commit/anshusingh-56/gst-billing-system?style=for-the-badge&color=22C55E" />
  <img src="https://img.shields.io/github/stars/anshusingh-56/gst-billing-system?style=for-the-badge&color=FACC15" />
</p>

<p align="center">
  <a href="#-key-features"><strong>Features</strong></a> •
  <a href="#-tech-stack"><strong>Tech Stack</strong></a> •
  <a href="#-architecture-flow"><strong>Architecture</strong></a> •
  <a href="#-gst-calculation-logic"><strong>GST Logic</strong></a> •
  <a href="#-quick-start"><strong>Quick Start</strong></a> •
  <a href="#-demo-credentials"><strong>Login</strong></a>
</p>

<!-- ===== ANIMATED DIVIDER ===== -->
<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=500&size=14&duration=1800&pause=400&color=22D3EE&center=true&vCenter=true&width=720&lines=%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81+%F0%9F%9A%80+RETAIL+BILLING+SYSTEM+%F0%9F%9A%80+%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81%E2%94%81" alt="Animated Divider" />
</p>

## 🎯 About The Project

A modular, CLI-based **GST Billing & Inventory Management System** built for real-world retail workflows. It combines **secure role-based login**, **live inventory tracking**, **automatic GST calculation**, **custom exception handling**, **timestamped logging**, and **visual sales analytics** — all backed by a structured **SQLite** database.

---

## 🛠️ Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,sqlite,git,github,vscode" alt="Tech Stack Icons" />
</p>

<p align="center">
  <code>Python 3</code> • <code>SQLite3</code> • <code>Pandas</code> • <code>Matplotlib</code> • <code>Hashlib (SHA-256)</code> • <code>Logging</code> • <code>OOP</code>
</p>

---

## ✨ Key Features

<table>
  <tr>
    <td width="50%">
      <h3>🔐 Security & RBAC</h3>
      <ul>
        <li>Separate <b>Admin</b> & <b>Cashier</b> roles</li>
        <li><b>SHA-256</b> password hashing (<code>hashlib</code>)</li>
        <li>Parameterized SQL queries (SQL injection safe)</li>
      </ul>
    </td>
    <td width="50%">
      <h3>🧾 Smart GST Billing</h3>
      <ul>
        <li>Unique invoice IDs (<code>INV-YYYY-XXXX</code>)</li>
        <li>Auto <b>CGST + SGST</b> (intra-state) vs <b>IGST</b> (inter-state)</li>
        <li>Automatic stock deduction on bill save</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%">
      <h3>📦 Inventory & Customers</h3>
      <ul>
        <li>Full product CRUD (Admin-only delete)</li>
        <li>Automatic <b>Low-Stock Alerts</b></li>
        <li>Customer lookup by 10-digit phone number</li>
      </ul>
    </td>
    <td width="50%">
      <h3>📊 Reports & Logging</h3>
      <ul>
        <li>PNG sales charts via <code>matplotlib</code> & <code>pandas</code></li>
        <li>One-click <b>CSV & JSON</b> invoice backups</li>
        <li>Timestamped logs in <code>logs/app.log</code></li>
      </ul>
    </td>
  </tr>
</table>

---

## 🏗️ Architecture Flow

```text
  [ 👤 User CLI (main.py) ]
              │
              ▼
  [ 🔐 Auth Service (SHA-256 & RBAC) ]
              │
              ▼
  [ ⚙️ Business Services ]
   ├── Product Service   ──► Inventory & Low-Stock Alerts
   ├── Customer Service  ──► Add / View / Phone Search
   └── Invoice Service   ──► GST Engine (CGST / SGST / IGST)
              │
      ┌───────┼───────────────┐
      ▼       ▼               ▼
[ 🗄️ SQLite ] [ 📊 Reports ] [ 📝 Logger ]
 db_manager    Charts/CSV     logs/app.log
