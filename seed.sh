#!/bin/bash
# Run this script after deploying to Railway to seed initial data

echo "🚀 Seeding database..."
python manage.py migrate
python manage.py cargar_datos_iniciales
python manage.py cargar_contenido_infom

echo "👤 Creating superuser (follow prompts)..."
python manage.py createsuperuser

echo "✅ Done!"
