@echo off
echo ========================================
echo Clean Migration Setup
echo ========================================
echo.

echo Step 1: Removing old migration files (except __init__.py)...
if exist products\migrations\0001_initial.py del products\migrations\0001_initial.py
if exist cart\migrations\0001_initial.py del cart\migrations\0001_initial.py
if exist orders\migrations\0001_initial.py del orders\migrations\0001_initial.py
if exist coupons\migrations\0001_initial.py del coupons\migrations\0001_initial.py
echo Old migration files removed.
echo.

echo Step 2: Removing database file (if exists)...
if exist db.sqlite3 del db.sqlite3
echo Database file removed.
echo.

echo Step 3: Creating fresh migrations...
python manage.py makemigrations accounts
python manage.py makemigrations products
python manage.py makemigrations cart
python manage.py makemigrations orders
python manage.py makemigrations coupons
echo.

echo Step 4: Applying migrations...
python manage.py migrate
echo.

echo ========================================
echo Migration Complete!
echo ========================================
echo.
echo You can now create a superuser with:
echo   python manage.py createsuperuser
echo.
pause
