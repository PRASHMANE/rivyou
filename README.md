# 🚀 Rivyou Product Search Platform

> A production-inspired **Product Search & Discovery Platform** built with **Django REST Framework, PostgreSQL, React, Celery, Redis, and JWT Authentication**.

Designed as a backend engineering assignment with a focus on **authentication, intelligent search ranking, asynchronous processing, analytics, and scalable REST APIs**.

---

# 📌 Project Overview

Users searching for products often receive irrelevant results because many accessories contain product-related keywords for marketing purposes.

### Example

A user searches:

```text
smartphone
```

Without ranking:

```
USB Charger
Back Cover
Samsung Galaxy
Phone Case
iPhone
```

This creates a poor user experience.

### Solution

This platform implements a **3-Level Relevance Ranking Algorithm**.

```
Tier 1
Category Match
↓

Tier 2
Tag Match
↓

Tier 3
Product Name / Description Match
```

This ensures actual smartphones always appear before accessories mentioning smartphones.

---

# ✨ Features

## 🔐 Authentication

* JWT Authentication
* User Registration
* Login
* Logout
* Password Hashing
* Protected APIs
* Token Blacklisting
* 7-Day Token Expiry

---

## 🔍 Intelligent Product Search

Supports:

* Category Matching
* Tag Matching
* Partial Search
* Case-Insensitive Search
* Category Filters
* Result Limiting
* Relevance Scoring
* Rank Reason

Example:

```
Search

↓

smartphone

↓

1. Samsung Galaxy S24
Category Match

2. iPhone 15 Pro
Category Match

3. USB-C Charger
Tag Match

4. Mobile Back Cover
Tag Match
```

---

## 📊 Analytics

Provides:

* Total Products
* Total Users
* Total Searches
* Popular Search Keywords

---

## ⚡ Background Processing

Implemented using:

* Celery
* Redis

Every search is logged asynchronously without blocking API responses.

```
Search Request

↓

Return Products Immediately

↓

Celery Worker

↓

Save Search History

↓

PostgreSQL
```

---

## 📚 API Documentation

Interactive Swagger UI included.

---

## 🎨 Frontend

React Dashboard includes:

* Login
* Registration
* Product Search
* Product Cards
* Category Filtering
* JWT Authentication

---

# 🏗️ System Architecture

```
                React Frontend
                      │
                      ▼
             Django REST Framework
                      │
        ┌─────────────┼─────────────┐
        ▼             ▼             ▼
 Authentication   Product Search   Analytics
        │             │             │
        └─────────────┼─────────────┘
                      ▼
                 PostgreSQL
                      │
                      ▼
               Celery + Redis
                      │
                      ▼
             Search History Logging
```

---

# 🛠️ Tech Stack

## Backend

* Python
* Django
* Django REST Framework
* PostgreSQL
* Celery
* Redis
* JWT Authentication
* drf-yasg (Swagger)

## Frontend

* React
* Vite
* Tailwind CSS
* Axios
* React Router

---

# 📂 Project Structure

```
rivyou/

Backend/

config/

products/

users/

analytics/

Frontend/

src/

pages/

components/

README.md
```

---

# 📡 API Endpoints

## Authentication

| Method | Endpoint            |
| ------ | ------------------- |
| POST   | /api/auth/register/ |
| POST   | /api/auth/login/    |
| POST   | /api/auth/logout/   |

---

## Products

| Method | Endpoint                           |
| ------ | ---------------------------------- |
| GET    | /api/products/search/              |
| GET    | /api/products/<id>/                |
| GET    | /api/products/category/<category>/ |

---

## Analytics

| Method | Endpoint                  |
| ------ | ------------------------- |
| GET    | /api/analytics/dashboard/ |

---

# 🔍 Search Ranking Algorithm

Priority:

```
Category Match
        │
        ▼
Exact Tag Match
        │
        ▼
Partial Tag Match
        │
        ▼
Product Name Match
        │
        ▼
Description Match
```

Example

Searching:

```
smartphone
```

Results:

```
Samsung Galaxy
(Category Match)

↓

iPhone 15

(Category Match)

↓

USB Charger

(Tag Match)

↓

Back Cover

(Tag Match)
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/rivyou-product-search.git
```

---

## Backend

```bash
cd backend

python -m venv venv

source venv/bin/activate

pip install -r requirements.txt
```

Run migrations

```bash
python manage.py migrate
```

Import products

```bash
python manage.py import_products products_data.csv
```

Run server

```bash
python manage.py runserver
```

---

## Frontend

```bash
cd frontend

npm install

npm run dev
```

---

## Redis

```bash
redis-server
```

---

## Celery

```bash
celery -A config worker -l info
```

---

# 📷 Screenshots

## Login

(Add Screenshot)

---

## Dashboard

(Add Screenshot)

---

## Product Search

(Add Screenshot)

---

## Swagger

(Add Screenshot)

---

## Analytics

(Add Screenshot)

---

# 🔐 Authentication Flow

```
Register

↓

Login

↓

JWT Token

↓

Authorization Header

↓

Protected APIs
```

---

# ⚡ Async Processing

```
User Search

↓

API Response

↓

Celery Queue

↓

Redis Broker

↓

Worker

↓

SearchHistory Table
```

---

# 📈 Performance Optimizations

* Database Indexing
* Background Task Processing
* JWT Authentication
* Optimized ORM Queries
* Aggregation Queries
* Modular Architecture

---

# 🚀 Future Improvements

* Elasticsearch Integration
* Redis Search Caching
* Docker Support
* Kubernetes Deployment
* CI/CD Pipeline
* Fuzzy Search
* Search Suggestions
* Role-Based Access Control
* Cursor Pagination
* Recommendation Engine

---

# 🧪 Testing

Run tests

```bash
python manage.py test
```

---

# 👨‍💻 Author

**Prashanth V**

Backend Developer | Python | Django | AI Engineer

GitHub:

https://github.com/PRSHMANE

LinkedIn:

https://linkedin.com/in/prashanth1615

---

# 📄 License

This project was developed as part of a Backend Engineering assignment and is intended for educational and portfolio purposes.

---

# ⭐ If you found this project useful, consider giving it a star!
