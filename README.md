
# 🍔 Restaurant Web Project

A full-stack café and restaurant management web application built using **Django**.  
This project allows customers to browse the menu, register/login, add items to cart, book tables, and submit feedback, while administrators can manage content through the Django admin panel.

---

## 🚀 Features

### 👤 Customer Features
- User Signup & Login (Django Authentication)
- Secure Password Validation
- Browse Categorized Food Menu
- Add to Cart (Session-based)
- Book a Table with Email Confirmation
- Submit Feedback with Rating & Image Upload

### 🛠 Admin Features
- Manage Menu Items (Add / Edit / Delete)
- Manage Categories
- View Table Bookings
- View Customer Feedback
- Full Django Admin Control

---

## 🧩 Tech Stack

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS, Bootstrap
- **Database:** SQLite
- **Authentication:** Django Built-in Auth System
- **Email Service:** Django SMTP Integration

---

## 📂 Installation & Setup

### 1️⃣ Clone Repository
```bash
git clone https://github.com/NEMESIS00000/Restaurant_Web_Project.git
cd Restaurant_Web_Project
````

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Apply Migrations

```bash
python manage.py migrate
```

### 5️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

### 6️⃣ Run Server

```bash
python manage.py runserver
```

Visit:

* 🌐 User Site → [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
* 🔑 Admin Panel → [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 🔐 Security Features

* CSRF Protection
* Password Hashing
* Django Password Validators
* Role-based Access (Admin vs User)
* Server-side Form Validation

---

## 📌 Project Modules

* Home Page
* Menu Page
* Cart System
* Booking System
* Feedback System
* Admin Dashboard

---

## 🛠 Future Improvements

* Online Payment Integration
* Order History
* Search & Filtering
* Real-time Cart Updates

---

## Deploy on Render

Connect this repository in the Render Dashboard and create a Blueprint from
`render.yaml`. The Blueprint creates a free Python web service and PostgreSQL
database in Singapore, generates the Django secret key, collects static files,
and runs migrations. The free Render database expires after 30 days.

The database starts empty. Create a Django superuser and add categories and menu
items through `/admin/`. Menu image paths are relative to `static/` (for example,
`images/f1.png`). You can run `python manage.py createsuperuser` locally against
the hosted database using its external connection URL if you enable access for
your IP. Keep credentials out of Git and remove temporary access afterward.

Set these optional web service environment variables to enable integrations:

| Feature | Variables |
| --- | --- |
| Booking confirmation emails | `RESEND_API_KEY` and `DEFAULT_FROM_EMAIL` from a verified Resend sender |
| Feedback image uploads | `AWS_STORAGE_BUCKET_NAME`, `AWS_S3_REGION_NAME`, `AWS_ACCESS_KEY_ID`, and `AWS_SECRET_ACCESS_KEY`. For an S3-compatible provider, also set `AWS_S3_ENDPOINT_URL`. |
| Google Maps | `GOOGLE_MAPS_API_KEY` restricted to your site's origin |

Without these settings, the hosted app still accepts bookings and text feedback.

---

## 📜 License

This project is licensed under the MIT License.

---

⭐ If you like this project, consider giving it a star on GitHub!


