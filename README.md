# PARLATEK — Django API + React

بک‌اند: Django + Django REST Framework (SQLite در فاز اولیه)
فرانت‌اند: React (Vite) — طرح و استایل همان طرح قبلی پروژه است.

## اجرا (دو ترمینال)

### ۱) بک‌اند
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py seed            # ورود محتوای اولیه خدمات و محصولات
python manage.py createsuperuser
python manage.py runserver
```

### ۲) فرانت‌اند
```powershell
cd frontend
npm install
npm run dev
```
سپس: http://localhost:5173  (درخواست‌های `/api` خودکار به Django پروکسی می‌شوند)

## API
| مسیر | متد | توضیح |
|---|---|---|
| `/api/content/` | GET | خدمات، محصولات و موضوعات فرم |
| `/api/contact/` | POST | ثبت پیام تماس |

محتوای خدمات و محصولات از `http://127.0.0.1:8000/admin/` قابل ویرایش است.

## ساختار
```
apps/core/      models, serializers, api.py, admin, seed command
config/         settings, urls
frontend/src/   App.jsx, api.js, components/
```
