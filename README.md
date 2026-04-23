# 💧 Water Delivery API (Django REST Framework)

This project is a RESTful API built with Django and Django REST Framework (DRF) for managing a water delivery service system. It includes user authentication, order management, and role-based data handling for admins and drivers.

## 🚀 Features

* 🔐 JWT Authentication (secure API access)
* 📦 Order management system
* 👤 Customer (Mijoz) management
* 🚚 Driver (Haydovchi) assignment
* 🧑‍💼 Custom Admin model (based on AbstractUser)
* 📊 Pagination, filtering, searching, and ordering
* 📄 Swagger API documentation

## 🗂 Models

* **Suv (Water)**: brand, price, volume (liters), description
* **Mijoz (Customer)**: name, phone, address, debt
* **Admin (Custom User)**: name, age, working hours
* **Haydovchi (Driver)**: name, phone, shift
* **Buyurtma (Order)**:

  * water
  * customer
  * quantity
  * total price
  * order date
  * accepted admin
  * assigned driver

## ⚙️ API Functionality

### Suv & Mijoz (APIView)

* List
* Create
* Retrieve
* Update (PUT / PATCH)
* Delete

### Buyurtma (Generics)

* List (with pagination)
* Create

### Admin & Haydovchi

* List
* Retrieve

## 🔍 Extra Features

* 🔎 Search customers by name and phone number
* 📅 Ordering orders by date
* 🔄 Filtering orders by water and customer
* 📄 Pagination for orders

## ✅ Validations

* ❌ Order cannot be created if customer's debt exceeds 500,000
* ❌ Water volume cannot exceed 19 liters
* ❌ Admin must be at least 19 years old

## 🔐 Authentication

All endpoints are protected using JWT authentication.

## 📘 API Documentation

Swagger UI is available for testing and exploring endpoints.

## 🛠 Technologies Used

* Python
* Django
* Django REST Framework
* SimpleJWT
* drf-yasg (Swagger)

## ▶️ Installation

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## 📌 Notes

This project was developed as part of an exam task to demonstrate backend development skills using DRF.

---
