# 🧾 Billing System (Django)

## 📌 Overview

This is a simple billing system built using Django. It allows users to generate bills for multiple products, calculate tax, and return change using available cash denominations.

---

## 🚀 Features

* Add multiple products dynamically (using JavaScript)
* Calculate subtotal, tax, and total bill
* Accept customer payment
* Calculate balance amount
* Return change using available denominations
* Purchase history tracking
* View detailed purchase items
* Asynchronous email sending using threading

---

## 🏗️ Tech Stack

* Python 3
* Django
* SQLite
* HTML, CSS, JavaScript

---

## 📂 Project Structure

billing_project/
│
├── billing_project/   # Project settings
├── billings/          # Billing app
├── products/          # Product app
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md

---

## ⚙️ Setup Instructions

### 1. Install dependencies

pip install -r requirements.txt

### 2. Run migrations

python manage.py migrate

### 3. Create superuser (for admin)

python manage.py createsuperuser

### 4. Run server

python manage.py runserver

---

## 🧪 How to Use

1. Go to Django Admin
   http://127.0.0.1:8000/admin/

2. Add:

   * Products
   * Denominations

3. Open billing page
   http://127.0.0.1:8000/

4. Steps:

   * Select products
   * Enter quantity
   * Enter paid amount
   * Enter available denominations
   * Click **Generate Bill**

---

## 💰 Denomination Logic

* Uses greedy approach
* Higher denominations are prioritized first
* Returns optimal combination of notes

Example:
Change = ₹428
Output = ₹200×2, ₹20×1, ₹5×1, ₹2×1, ₹1×1

---

## 📧 Email Feature

* Email is sent asynchronously using threading
* Does not block the main request

---

## 📌 Notes

* Products and denominations must be added via admin panel
* System handles multiple products in a single bill
* Purchase history is stored and viewable

---

## 👨‍💻 Author

Jagadis Swain
