# BMS-system
# 🏙️ Booking Management System (BMS)
### Smart City — Car Licensing & ID Services

A Python terminal application that simulates a real-world booking system for a government car licensing and ID service center. Built with structured data, secure authentication, and data analysis features.

---

## 🚀 Features

- **Secure Registration & Login** — password validation with uppercase/lowercase enforcement
- **5 Available Services** — New Car ID, Renew Car ID, New Driving License, Renew Driving License, Lost ID
- **Smart Slot Management** — displays only available time slots with remaining spots in real time
- **Booking Confirmation** — full reservation summary with name, ID, service, date, and time slot
- **Data Science Report** — automatically calculates mean reservations, most crowded day, and least crowded day for Service #1

---

## 📋 How to Run

Make sure you have Python 3 installed, then:

```bash
python bms.py
```

No external libraries needed — pure Python!

---

## 🖥️ Program Flow

```
Launch → Data Science Report
       → Sign Up (username + strong password)
       → Login
       → Select Service → Select Day → Select Time Slot
       → Enter Name & ID → Booking Confirmed ✅
```

---

## 🔐 Password Requirements

- Exactly 8 characters
- Letters only (no numbers or symbols)
- Must contain both uppercase and lowercase letters

---

## 📊 Data Science Functions

| Function | Description |
|---|---|
| `calculate_mean()` | Mean of all reservations across all days and slots |
| `most_crowded_day()` | Day with the highest total bookings |
| `least_crowded_day()` | Day with the lowest total bookings |

---

## 📁 Project Structure

```
BMS/
├── bms.py       # Main application
└── README.md    # Project documentation
```

---

## 🛠️ Built With

- Python 3
- Built-in data structures (dictionaries, lists)
- No external dependencies

---

*Built as part of the Smart City simulation project.*

