#  Task Manager API (Django + DRF + JWT + RBAC)

A Task Manager Web Application built using **Django**, **Django REST Framework (DRF)**, and **JWT Authentication**.  
Users can **register**, **log in**, and **manage tasks** with access controlled by **roles (Admin/User)**.

---

##  Features

### **Authentication**
- Register user account (HTML + API)
- Login using **JWT Access & Refresh Tokens**
- Token refresh endpoint

###  **Task Management**
- Create Task  
- List Tasks  
- Update Task  
- Delete Task  
- Mark complete/incomplete  

### 🛡 **Role-Based Access Control (RBAC)**
- **Admin**  
  - Can view/create/update/delete **any user's tasks**
- **User**  
  - Can manage **only their own tasks**

---

##  Technology Stack

- Python 3.9+
- Django 4.x
- Django REST Framework
- SimpleJWT (djangorestframework-simplejwt)
- SQLite Database
- Bootstrap 5 + Crispy Forms
- Virtual Environment recommended

---

#  Installation Guide

###  1. Clone the project
```
git clone <your-repo-url>
cd taskmanager
```

###  2. Create & activate virtual environment

#### Windows:
```
python -m venv venv
venv\Scripts\activate
```

#### Linux/Mac:
```
python3 -m venv venv
source venv/bin/activate
```

###  3. Install dependencies
```
pip install -r requirements.txt
```

---

#  Run Database Migrations

```
python manage.py makemigrations
python manage.py migrate
```

---

#  Create Superuser

```
python manage.py createsuperuser
```

---

#  Create User Roles (Groups)

Run Django shell:

```
python manage.py shell
```

Then:

```python
from django.contrib.auth.models import Group

Group.objects.get_or_create(name='Admin')
Group.objects.get_or_create(name='User')
exit()
```

### Assign a user to Admin group:

```
python manage.py shell
```

```python
from django.contrib.auth.models import User, Group

u = User.objects.get(username='ankit')   # change username
g = Group.objects.get(name='Admin')
u.groups.add(g)
u.save()
exit()
```

---

#  Run Project

```
python manage.py runserver
```

---

#  Web Pages (HTML UI)

| URL | Description |
|------|-------------|
| `/signup/` | User Registration Page |
| `/login/` | User Login Page |
| `/dashboard/` | Shows JWT Tokens + User Info |
| `/logout/` | Log out user |

---

#  API Authentication (JWT)

##  Login → Get Access + Refresh Token  
```
POST /api/auth/login/
```

Body:
```json
{
  "username": "ankit",
  "password": "test1234"
}
```

Response:
```json
{
  "refresh": "xxxx",
  "access": "yyyy"
}
```

---

## ♻ Refresh Token → Get New Access Token  
```
POST /api/auth/refresh/
```

Body:
```json
{
  "refresh": "xxxx"
}
```

Response:
```json
{
  "access": "new-access-token"
}
```

---

# Access Protected APIs

Each protected request must include:

```
Authorization: Bearer <access_token>
```

---

#  API Endpoints Summary

##  Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register/` | Register user (API) |
| POST | `/api/auth/login/` | JWT login |
| POST | `/api/auth/refresh/` | Refresh access token |

---

##  Tasks
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tasks/` | List tasks (Admin = all, User = own tasks) |
| POST | `/api/tasks/` | Create new task |
| GET | `/api/tasks/<id>/` | Get single task |
| PUT/PATCH | `/api/tasks/<id>/` | Update task |
| DELETE | `/api/tasks/<id>/` | Delete task |

---

#  RBAC Rules (Role-Based Access Control)

###  **Admin**
- Can access **all tasks**
- Can update/delete any task

###  **User**
- Can access **only own tasks**
- Gets `403 Forbidden` for others’ tasks

RBAC is handled via:
```
request.user.groups.filter(name='Admin').exists()
```

---

#  Project Structure

```
taskmanager/
│── api/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│   ├── forms.py
│── templates/
│   ├── signup.html
│   ├── login.html
│   ├── dashboard.html
│── taskmanager/
│   ├── settings.py
│   ├── urls.py
│── static/
│── manage.py
│── requirements.txt
```

---

#  Testing Guide

Use Postman or Thunderclient:

### Test login:
1. `POST /api/auth/login/`
2. Copy **access token**
3. Use in header:

```
Authorization: Bearer <token>
```

### Test tasks:
- `GET /api/tasks/`
- `POST /api/tasks/`  
- `PUT/PATCH /api/tasks/<id>/`
- `DELETE /api/tasks/<id>/`

---

#  Conclusion

This project demonstrates:

- JWT Authentication  
- RBAC with Django Groups  
- DRF Viewsets + Permissions  
- HTML + API hybrid login system  
- Task CRUD system protected by JWT  

---



