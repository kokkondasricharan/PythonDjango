# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Django learning project focused on **Class-Based Views (CBVs)** with a school management system. It demonstrates Django fundamentals including models, views, templates, and admin integration using a simple School-Student relationship.

## Development Commands

### Running the Project
```bash
# Start development server
python manage.py runserver

# Access points:
# - Main app: http://localhost:8000/
# - School list: http://localhost:8000/basic_app/
# - Admin interface: http://localhost:8000/admin/
```

### Database Management
```bash
# Apply migrations
python manage.py migrate

# Create new migrations after model changes
python manage.py makemigrations

# Create superuser for admin access
python manage.py createsuperuser
```

### Testing and Development
```bash
# Run tests
python manage.py test

# Interactive Django shell
python manage.py shell

# Run specific app tests
python manage.py test basic_app
```

## Architecture Overview

### Project Structure
- **Single App Design**: `basic_app` contains all functionality
- **Database**: SQLite3 for development (db.sqlite3)
- **Templates**: Two-level structure (project-level + app-level)
- **Models**: School (1) → Student (many) relationship

### Key Models
```python
# basic_app/models.py
class School:
    - name, principal, location
    - Related students via 'students' attribute

class Student:
    - name, age, school (ForeignKey)
```

### Class-Based Views Pattern
The project demonstrates three main CBV types:
1. **TemplateView** (`IndexView`) - Static content rendering
2. **ListView** (`SchoolListView`) - Object listing at `/basic_app/`
3. **DetailView** (`SchoolDetailView`) - Single object display at `/basic_app/<pk>/`

### URL Routing Structure
```
/ → IndexView (home page)
/admin/ → Django admin
/basic_app/ → SchoolListView
/basic_app/<id>/ → SchoolDetailView
```

### Template Hierarchy
- `templates/base.html` - Project-wide base with Bootstrap navigation
- `basic_app/templates/basic_app/base_app_base.html` - App-specific base
- School list/detail templates extend app base

## Working with This Codebase

### Adding New Models
- Create in `basic_app/models.py`
- Register in `basic_app/admin.py` for admin access
- Run `makemigrations` and `migrate`

### Creating New Views
- Follow CBV patterns in `basic_app/views.py`
- Add URL patterns to `basic_app/urls.py`
- Create corresponding templates in `basic_app/templates/basic_app/`

### Template Development
- Bootstrap 3.3.7 is included via CDN in base.html
- App templates should extend `basic_app/base_app_base.html`
- Use Django's URL reversing with namespace 'basic_app'

### Database Seeding
- Use Django admin at `/admin/` to add test data
- Or create fixtures/management commands for bulk data

## Key Configuration

### Settings Location
`advcbv/settings.py` contains all Django configuration:
- DEBUG=True for development
- SQLite database configured
- basic_app registered in INSTALLED_APPS
- Standard middleware stack enabled

### Static Files
- Bootstrap loaded from CDN (no local static files currently)
- STATIC_URL configured as '/static/'

This project serves as a foundation for understanding Django CBVs and can be extended with additional models, views, and functionality as needed.