# 🎓 Students App - PromptCraft 2026 HyperText Competition

## Overview

This is a dedicated Django app for managing student certificates in hypertext format. It's part of the **PromptCraft 2026 HyperText Competition** submission.

## 📁 Folder Structure

```
students/
├── management/
│   └── commands/
│       ├── __init__.py
│       └── load_students.py     # Management command to load student data
├── migrations/
│   └── __init__.py
├── templates/
│   └── students/
│       ├── student_list.html    # Grid view of all students
│       └── student_detail.html  # Individual student page with certificate
├── __init__.py
├── admin.py                     # Django admin configuration
├── apps.py                      # App configuration
├── models.py                    # Student model with hypertext methods
├── tests.py                     # Test cases
├── urls.py                      # URL routing for student views
├── views.py                     # Views for listing and details
└── README.md                    # This file
```

## 🎯 Features

### Model: Student
The `Student` model stores all information for each student:
- `timestamp` - When the record was submitted
- `email` - Student's email address
- `name` - Full name
- `roll_no` - Unique roll number (primary identifier)
- `date_of_joining` - Course joining date
- `assessment_completed` - Yes/No status
- `certificate_link` - Google Drive certificate URL
- `completion_date` - Optional completion date
- `created_at` - Record creation timestamp

### Methods:
- `get_certificate_hypertext_name()` - Returns formatted name: `ROLLNO_XX_CERTIFICATE`
- `get_direct_certificate_link()` - Converts Google Drive links to preview format

### Views:
1. **student_list** (`/students/`) - Grid view of all students with certificate buttons
2. **student_detail** (`/students/<roll_no>/`) - Detailed view with certificate preview

## 🚀 Usage

### Loading Student Data

Use the management command to load the competition dataset:

```bash
python manage.py load_students
```

This will:
- Clear existing student records
- Load all 19 entries from the dataset
- Handle duplicate roll numbers (keeps latest)
- Display loading progress
- Show sample hypertext certificate names

### Accessing Students

**List all students:**
```
http://127.0.0.1:8000/students/
```

**View individual student:**
```
http://127.0.0.1:8000/students/24KN1A6107/
```

## 📊 Dataset

The app contains data for **17 unique students** (19 total entries with 2 duplicates):

| Roll Number | Name | Status |
|------------|------|--------|
| 23KN1A6139 | Kambhampati Vijaya Sri Vyshnavi Devi | ✅ |
| 23KN1A6181 | Logisa G L V N Jyoshith Sai | ✅ |
| 23KN1A61B4 | NAGURBEE SHAIK | ✅ |
| 23KN1A61C8 | VEMA NAGALAKSHMI | ✅ |
| 24KN1A6132 | Gandham Amrutha | ✅ |
| ... | ... | ... |

## 🎨 Templates

### student_list.html
- Beautiful card grid layout
- Purple and pink gradient colors
- Student avatars with first letter
- Certificate access buttons
- Statistics dashboard

### student_detail.html
- Full student profile header
- Information grid
- Certificate hypertext name display
- Embedded certificate preview
- Direct link buttons

## 🔗 URL Patterns

```python
# students/urls.py
path('', views.student_list, name='list')                    # /students/
path('<str:roll_no>/', views.student_detail, name='detail')  # /students/24KN1A6107/
```

## 🎯 Hypertext Format

Each certificate follows the standardized naming convention:

```
ROLLNO_XX_CERTIFICATE
```

**Examples:**
- `24KN5A6107_CERTIFICATE` - Havyamsh Maruthai
- `24KN1A6132_CERTIFICATE` - Gandham Amrutha
- `23KN1A61B4_CERTIFICATE` - NAGURBEE SHAIK

## 🛠️ Admin Interface

The app includes a custom admin interface:
- List view with roll number, name, email, joining date, and status
- Search by roll number, name, or email
- Filter by assessment completion and joining date
- Ordered by roll number

Access at: `http://127.0.0.1:8000/admin/students/student/`

## 🎨 Design

The students app features:
- **Modern gradient colors** (Purple, Pink, Blue)
- **Card-based layout** with smooth animations
- **Responsive design** for all devices
- **Professional typography** (DM Serif Display, DM Sans, Space Mono)
- **Interactive hover effects** throughout

## 📝 Integration

This app integrates with the main Django project:

1. **Settings:** Added to `INSTALLED_APPS` in `mlproject/settings.py`
2. **URLs:** Mounted at `/students/` in main `urls.py`
3. **Templates:** Uses shared base template from predictor app
4. **Database:** Shares database with other apps

## ✅ Competition Requirements

This app fulfills all PromptCraft 2026 requirements:
- ✅ Hypertext certificate format
- ✅ Standardized naming: `ROLLNO_XX_CERTIFICATE`
- ✅ Google Drive link conversion
- ✅ All student data displayed
- ✅ Certificate accessibility
- ✅ Professional UI design

## 🔄 Development

### Running Migrations
```bash
python manage.py makemigrations students
python manage.py migrate
```

### Testing
```bash
python manage.py test students
```

### Creating Superuser (for admin)
```bash
python manage.py createsuperuser
```

## 📦 Dependencies

This app requires:
- Django 4.2+
- No additional packages (uses Django core only)

## 🎉 Success!

Your student certificate system is now organized in a clean, separate app structure!
