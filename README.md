# E-Commerce Backend (Django + DRF)

## Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

## Setup Instructions

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional - for Django Admin)

```bash
python manage.py createsuperuser
```

### 6. Run Development Server

```bash
python manage.py runserver
```

The backend will be available at: **http://127.0.0.1:8000/**

## API Endpoints

Once running, you can access:

- **API Root**: http://127.0.0.1:8000/api/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Dashboard**: http://127.0.0.1:8000/dashboard/
- **Auth Endpoints**:
  - Register: `POST /api/auth/register/`
  - Login: `POST /api/auth/token/`
  - Get Current User: `GET /api/auth/me/`
- **Products**: `GET /api/products/`
- **Cart**: `GET /api/cart/`, `POST /api/cart/`, etc.
- **Orders**: `GET /api/orders/`, `POST /api/orders/`
- **Coupons**: `GET /api/coupons/`, `POST /api/coupons/validate/`

## Testing the API

You can test the API using:

1. **Browser**: Visit http://127.0.0.1:8000/api/products/
2. **Postman/Insomnia**: Use these tools to test POST/PUT/DELETE endpoints
3. **curl**: Use command line tool

Example:
```bash
curl http://127.0.0.1:8000/api/products/
```

## Troubleshooting

- **Port already in use**: Change port with `python manage.py runserver 8001`
- **Module not found**: Make sure virtual environment is activated
- **Database errors**: Run `python manage.py migrate` again
