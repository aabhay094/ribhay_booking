# RiBhay Appointment Booking — Edit Guide

## Project chalane ke liye (Termux/Acode)

```
cd ribhay_booking
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Browser me kholo: `http://127.0.0.1:8000/`
Admin panel: `http://127.0.0.1:8000/admin/`

## 3 Pages

| Page | URL | Template file |
|---|---|---|
| Home (form) | `/` | `templates/home.html` |
| Developers | `/developers/` | `templates/developers.html` |
| Success | `/success/` | `templates/success.html` |

Header/Footer sab pages me `templates/base.html` se aata hai — ek jagah edit karo, sab pages me apply ho jayega.

## Kaha kya edit karna hai

**Colors / theme badalne ke liye**
`static/css/style.css` — sabse upar `:root { ... }` me variables hain (`--cyan`, `--amber`, `--bg` etc). Bas yahi values change karo.

**Home page ka form (fields add/remove)**
1. `appointments/models.py` — `Appointment` model me field add karo
2. `appointments/forms.py` — `fields` list me naam add karo + widget styling
3. `templates/home.html` — form me `{{ form.fieldname }}` add karo
4. Terminal me: `python manage.py makemigrations` phir `python manage.py migrate`

**Developers page (Riya & Spider ki profile)**
Code me hardcode nahi hai — Django admin se dynamically manage hota hai:
1. `/admin/` login karo
2. "Developers" section me "Add Developer" karo
3. Name, role, bio, photo, email, github, linkedin bharo — save karte hi `/developers/` page pe apne aap dikh jayega

**Naya page add karna ho (4th page)**
1. `appointments/views.py` me naya function likho
2. `appointments/urls.py` me `path()` add karo
3. `templates/` me naya `.html` file banao jo `{% extends 'base.html' %}` se shuru ho

**Form submit hone ke baad kya hota hai**
`appointments/views.py` ke `home()` function me — valid form save hoke `/success/` pe redirect karta hai. Saare submissions `/admin/` me "Appointments" section me dikhte hain (name, email, phone, project type, message sab kuch).

## Important note (Termux fix)
`ribhay_booking/settings.py` ke top pe ek `os.link` patch hai — ye Termux ke FUSE filesystem me image upload error (`OSError: Errno 95`) ko fix karta hai. Isko delete mat karna, warna Developer photo upload karte time crash ho sakta hai.
