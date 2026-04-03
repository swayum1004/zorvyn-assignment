# 💰 Finance Dashboard (Full Stack)

A full-stack finance dashboard system built with **FastAPI + MongoDB + Streamlit UI** that enables users to manage financial records, analyze spending, and visualize insights with role-based access control.

---

## 🚀 Features

### 🔐 Authentication & Authorization

* User Registration & Login (JWT-based)
* Password hashing using bcrypt
* Role-Based Access Control (RBAC)

  * Viewer → Read-only
  * Analyst → Read + analytics
  * Admin → Full access

---

### 💰 Financial Records Management

* Create, Read, Update, Delete (CRUD) records
* Fields:

  * Amount
  * Type (Income/Expense)
  * Category
  * Date
  * Notes
* Filtering:

  * Type
  * Category
  * Date range

---

### 📊 Dashboard & Analytics

* Total Income / Expense / Net Balance
* Category-wise breakdown
* Monthly trends
* Advanced analytics (UI):

  * Income vs Expense trends
  * Top expense categories
  * Savings analysis

---

### 🎨 Interactive UI (Streamlit)

* Login & Register pages with role selection
* Dashboard with charts & metrics
* Add record form with validation
* View records with filters & export (CSV)
* Analytics page with interactive visualizations

---

## 🛠 Tech Stack

### Backend

* FastAPI
* MongoDB Atlas
* PyMongo
* JWT (python-jose)
* Passlib (bcrypt)

### Frontend

* Streamlit
* Plotly (charts)
* Pandas

---

## 📂 Project Structure

```bash
finance-dashboard/
│
├── app/
│   ├── config/
│   ├── routes/
│   ├── services/
│   ├── schemas/
│   └── utils/
│
├── ui.py / ui_enhanced.py
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone Repo

```bash
git clone <your-repo-url>
cd finance-dashboard
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables

Create `.env` file:

```env
MONGO_URI=your_mongodb_connection_string
DB_NAME=finance_db
SECRET_KEY=your_secret_key
```

---

### 5. Run Backend

```bash
uvicorn app.main:app --reload
```

👉 API Docs: http://127.0.0.1:8000/docs

---

### 6. Run UI

```bash
streamlit run ui_enhanced.py
```

---

## 🔗 API Endpoints

### Auth

* `POST /auth/register`
* `POST /auth/login`

### Records

* `POST /records`
* `GET /records`
* `PUT /records/{id}`
* `DELETE /records/{id}`

### Dashboard

* `GET /dashboard/summary`
* `GET /dashboard/categories`
* `GET /dashboard/trends`

---

## 🔒 Security Features

* JWT Authentication
* Password hashing (bcrypt)
* Role-based authorization
* Input validation using Pydantic

---

## 🎯 Key Highlights

* Clean backend architecture (routes → services → DB)
* MongoDB aggregation pipelines for analytics
* Role-based access control implementation
* Interactive UI with charts and filters
* Full-stack integration

---

## 🚀 Future Improvements

* Budget tracking
* Notifications
* Multi-user collaboration
* File uploads (receipts)
* Dark mode

---

## 👨‍💻 Author

Swayum Hastwala
