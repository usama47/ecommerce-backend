# Clean Migration Guide

## Option 1: Automated Script (Windows)

Run the batch script:
```bash
cd D:\django\backend
venv\Scripts\activate
clean_migrate.bat
```

## Option 2: Manual Steps

### Step 1: Activate Virtual Environment
```bash
cd D:\django\backend
venv\Scripts\activate
```

### Step 2: Delete Old Migration Files (Optional - for clean start)
```bash
# Delete existing migration files (keep __init__.py)
del products\migrations\0001_initial.py
del cart\migrations\0001_initial.py
del orders\migrations\0001_initial.py
del coupons\migrations\0001_initial.py
```

### Step 3: Delete Database (Optional - for clean start)
```bash
del db.sqlite3
```

### Step 4: Create Fresh Migrations
```bash
python manage.py makemigrations accounts
python manage.py makemigrations products
python manage.py makemigrations cart
python manage.py makemigrations orders
python manage.py makemigrations coupons
```

Or create all at once:
```bash
python manage.py makemigrations
```

### Step 5: Apply Migrations
```bash
python manage.py migrate
```

### Step 6: Create Superuser
```bash
python manage.py createsuperuser
```

## Verification

After migrations, verify everything worked:
```bash
python manage.py showmigrations
```

All apps should show `[X]` (migrated) status.

## If You Get Errors

1. **"No such table" errors**: Make sure you ran `python manage.py migrate`
2. **"Migration conflicts"**: Delete migration files and database, start fresh
3. **"Module not found"**: Make sure virtual environment is activated

## Order Matters!

The migration order is important because of foreign key dependencies:
1. `accounts` (User model - no dependencies)
2. `products` (depends on nothing)
3. `coupons` (depends on products)
4. `cart` (depends on accounts and products)
5. `orders` (depends on accounts, products, coupons)

But `makemigrations` handles this automatically!
