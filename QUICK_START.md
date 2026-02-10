# Quick Start Guide

## Step-by-Step Setup

### 1. Setup Backend (Django)

```bash
# Navigate to backend folder
cd backend

# Create virtual environment (Windows)
python -m venv venv
venv\Scripts\activate

# Create virtual environment (Linux/Mac)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Run server
python manage.py runserver
```

✅ Backend will be running at: **http://127.0.0.1:8000**

### 2. Setup Frontend (Flutter)

**In a NEW terminal window:**

```bash
# Navigate to project root
cd D:\django

# Get dependencies
flutter pub get

# Run Flutter app
flutter run
```

## Testing the Connection

1. **Backend API Test**: Open http://127.0.0.1:8000/api/products/ in browser
2. **Flutter App**: Should connect to backend automatically

## Important URLs

- **API Root**: http://127.0.0.1:8000/api/
- **Admin Panel**: http://127.0.0.1:8000/admin/
- **Products API**: http://127.0.0.1:8000/api/products/

## Common Commands

### Backend
```bash
python manage.py runserver          # Start server
python manage.py makemigrations     # Create migrations
python manage.py migrate            # Apply migrations
python manage.py createsuperuser    # Create admin user
```

### Frontend
```bash
flutter pub get                     # Install dependencies
flutter run                         # Run app
flutter run -d chrome               # Run on web
```

## Troubleshooting

**"ModuleNotFoundError"**
- Activate virtual environment: `venv\Scripts\activate` (Windows)

**"Port 8000 in use"**
- Use different port: `python manage.py runserver 8001`
- Update `apiBaseUrl` in `lib/core/utils/constants.dart`

**"Connection refused" in Flutter**
- Make sure backend is running
- For Android emulator, use `http://10.0.2.2:8000` instead of `127.0.0.1:8000`
