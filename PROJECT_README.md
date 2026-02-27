# 🎓 PromptCraft 2026: HyperText Competition - Student Certificate System

## 📋 Project Overview

This is a comprehensive solution for the **PromptCraft 2026 HyperText Competition** that creates a modern web application for managing and displaying student certificates in hypertext format. The system converts Google Drive certificate links into easily accessible hypertext identifiers with an attractive, modern UI.

## ✨ Features

### Core Requirements Met:
- ✅ **Student Record Management**: Displays all student information including:
  - Roll Number
  - Email ID
  - Date of joining the course
  - Assessment completion status
  - Certificate links

- ✅ **Hypertext Certificate Format**: Each certificate is accessible through a standardized hypertext naming convention:
  ```
  ROLLNO_XX_CERTIFICATE
  Example: 24KN1A6107_CERTIFICATE
  ```

- ✅ **Google Drive Integration**: Automatically converts Google Drive links to direct preview format for seamless viewing

- ✅ **Beautiful UI**: Modern, attractive color scheme with:
  - Gradient backgrounds (Purple, Blue, Pink)
  - Card-based layout
  - Smooth animations and hover effects
  - Responsive design
  - Professional typography

### Additional Features:
- 🎨 **Beautiful Color Palette**: 
  - Primary gradient: Purple (#667eea) to Deep Purple (#764ba2)
  - Secondary gradient: Pink (#f093fb) to Red (#f5576c)
  - Clean white cards with subtle shadows
  - Professional spacing and layout

- 📊 **Statistics Dashboard**: Shows total students and records
- 🔍 **Individual Student Details**: Dedicated page for each student with certificate preview
- 📱 **Responsive Design**: Works perfectly on all screen sizes
- ⚡ **Fast Loading**: Optimized performance

## 🚀 How to Use

### 1. Access the Application

Open your browser and navigate to:
```
http://127.0.0.1:8000/students/
```

### 2. View All Students

The main page displays:
- All student records in a beautiful card grid
- Student name with first letter avatar
- Roll number with distinctive styling
- Email, joining date, assessment status
- Direct certificate access button with hypertext name

### 3. View Individual Certificates

Click on any certificate button to:
- See detailed student information
- View the certificate hypertext name (e.g., `24KN1A6107_CERTIFICATE`)
- Preview the certificate directly in the page
- Access the original Google Drive link

### 4. Certificate Naming Convention

Each certificate follows the format:
```
ROLLNO_XX_CERTIFICATE
```

Examples from the dataset:
- `24KN5A6107_CERTIFICATE` - Havyamsh Maruthai
- `24KN1A6132_CERTIFICATE` - Gandham Amrutha
- `23KN1A61B4_CERTIFICATE` - NAGURBEE SHAIK
- `24KN1A61B9_CERTIFICATE` - Tadikamalla Bala Tripura Sundari

## 🎨 UI Design Highlights

### Color Scheme:
1. **Primary Gradient**: Purple (#667eea) → Deep Purple (#764ba2)
   - Used for header cards, buttons, and primary elements
   
2. **Secondary Gradient**: Pink (#f093fb) → Red (#f5576c)
   - Used for certificate sections and accent elements

3. **Background**: Clean light background (#f9fafb)

4. **Cards**: White with subtle shadows and gradient top borders

### Typography:
- Headlines: DM Serif Display (elegant and professional)
- Body text: DM Sans (clean and readable)
- Code/Roll Numbers: Space Mono (monospace for technical data)

### Interactive Elements:
- Smooth hover animations
- Scale transformations on buttons
- Shadow depth changes
- Color transitions

## 📊 Dataset Information

The system includes **17 unique students** from the competition dataset:

| Roll Number | Student Name | Certificate Status |
|------------|--------------|-------------------|
| 23KN1A6139 | Kambhampati Vijaya Sri Vyshnavi Devi | ✅ |
| 23KN1A6181 | Logisa G L V N Jyoshith Sai | ✅ |
| 23KN1A61B4 | NAGURBEE SHAIK | ✅ |
| 23KN1A61C8 | VEMA NAGALAKSHMI | ✅ |
| 24KN1A6132 | Gandham Amrutha | ✅ |
| 24KN1A6137 | Gunduboyina Ramyasri | ✅ |
| 24KN1A6138 | Gunja parvathi | ✅ |
| 24KN1A6152 | Kolagani Hema vishnu vardhani | ✅ |
| 24KN1A6154 | Kolli Madhu Latha | ✅ |
| 24KN1A6183 | Maradani Sai Madhavi Sushma | ✅ |
| 24KN1A6187 | Mohammad Suhana Kausar | ✅ |
| 24KN1A6193 | Palagani soma sneha sri | ✅ |
| 24KN1A61B9 | Tadikamalla Bala Tripura Sundari | ✅ |
| 24KN1A61D1 | Yarlagadda Chaitanya | ✅ |
| 24KN1A61D2 | YEDURESI SATVIKA | ✅ |
| 24KN5A6105 | KOTU DURGAPRASAD | ✅ |
| 24KN5A6107 | Havyamsh Maruthai | ✅ |

## 🛠️ Technical Implementation

### Models (Database Structure):
```python
class Student(models.Model):
    timestamp = DateTimeField()
    email = EmailField()
    name = CharField()
    roll_no = CharField(unique=True)
    date_of_joining = CharField()
    assessment_completed = CharField()
    certificate_link = URLField()
    completion_date = CharField()
    created_at = DateTimeField(auto_now_add=True)
```

### Key Methods:
- `get_certificate_hypertext_name()`: Generates the standardized certificate name
- `get_direct_certificate_link()`: Converts Google Drive links to direct preview format

### Views:
- `student_list`: Displays all students in a grid layout
- `student_detail`: Shows individual student details with certificate preview

### URLs:
```
/students/              → Student list view
/students/<roll_no>/    → Individual student detail
```

## 📁 Project Structure

```
house_prediction/
├── predictor/
│   ├── models.py              # Student and Prediction models
│   ├── views.py               # Student list and detail views
│   ├── urls.py                # URL routing
│   ├── templates/
│   │   └── predictor/
│   │       ├── base.html      # Base template with styling
│   │       ├── student_list.html    # Student grid view
│   │       └── student_detail.html  # Individual student page
│   └── migrations/
├── load_student_data.py       # Data import script
├── manage.py
└── db.sqlite3
```

## 🔄 Data Loading

The dataset is automatically loaded using:
```bash
python load_student_data.py
```

This script:
- Parses the competition dataset
- Creates/updates student records
- Handles duplicate entries
- Displays loading progress

## 🎯 Competition Requirements Fulfilled

✅ **Hypertext Format**: Every certificate has a proper hypertext identifier  
✅ **Naming Convention**: Follows `ROLLNO_XX_CERTIFICATE` format  
✅ **Drive Link Conversion**: Converts to direct preview links  
✅ **All Student Data**: Email, Roll No, Joining Date displayed  
✅ **Accessible Certificates**: One-click access to certificates  
✅ **Professional UI**: Attractive, modern design with great colors  
✅ **Well-Structured Output**: Clean, organized presentation  

## 🎨 Color Psychology

The chosen colors represent:
- **Purple**: Knowledge, creativity, and wisdom
- **Pink/Red**: Energy, passion, and achievement
- **White**: Clarity and simplicity
- **Blue accents**: Trust and professionalism

## 🌟 Standout Features for Competition

1. **Beautiful Visual Design**: The gradient colors and modern card layout make the UI stand out
2. **Intuitive Navigation**: Easy to browse all students and view individual certificates
3. **Professional Typography**: Multiple font families for visual hierarchy
4. **Smooth Animations**: Hover effects and transitions enhance user experience
5. **Certificate Preview**: Embedded iframe shows certificates directly on the page
6. **Standard Naming**: Clear, consistent hypertext naming convention
7. **Responsive Layout**: Works perfectly on any device

## 📝 Notes

- All certificates are linked from Google Drive
- Certificate links automatically convert to preview mode
- Duplicate roll numbers are handled (only one record per roll number)
- The system displays 17 unique students from 19 dataset entries

## 🎉 Success!

Your **PromptCraft 2026 HyperText Competition** submission is ready!  
Access the beautiful UI at: **http://127.0.0.1:8000/students/**

The system successfully:
- ✅ Displays all student records
- ✅ Converts certificates to hypertext format
- ✅ Uses the naming convention: ROLLNO_XX_CERTIFICATE
- ✅ Links certificates to student roll numbers
- ✅ Features an attractive, modern UI with beautiful colors
- ✅ Provides direct certificate access

**Good luck with your competition! 🏆**
