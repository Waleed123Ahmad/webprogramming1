# Medical Ethics Sharing Platform (University Project)

A professional, full-stack Django web application designed for university students, educators, and medical professionals to share, discover, and discuss ethical materials. The platform implements a strict **Editorial Approval System**, ensuring all public content meets professional standards.

---

## 🌟 Key Features

### 🔐 1. Comprehensive User Authentication
- **Registration**: Custom registration form with email support.
- **Login/Logout**: Secure session management using Django's built-in authentication framework.
- **Access Control**: Strict permission checks using `@login_required` decorators and `is_staff` flags.

### 📝 2. Medical Ethics Content Management
- **Multi-Category Sharing**: Support for Films, Theatre Plays, Literary Texts, Clinical Ethics Cases, and Ethics News.
- **Rich Data Posting**: Users can share titles, detailed text descriptions, and external reference links.
- **Personal Dashboard**: A "My Posts" page where users can track the real-time status of their submissions (**Pending**, **Approved**, or **Rejected**).

### 🔍 3. Advanced Discovery Tools
- **Live Search**: Search through titles and content using a responsive search bar.
- **Category Filtering**: Drill down into specific ethics topics with a dynamic category filter.
- **Public Post List**: A curated feed of only editor-approved materials.

### ⚖️ 4. Editorial Approval Workflow
- **State Machine**: Posts start as `pending`, then transition to `approved` or `rejected` by an editor.
- **Staff Panel**: Dedicated interface for users with `is_staff=True` to manage the content queue without accessing the complex Django Admin.

---

## 🛠️ Technical Stack

- **Backend Framework**: Django 6.0.5 (Python 3.12)
- **Database**: SQLite (Development-ready, portable)
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5.3 (Responsive Design)
- **Icons**: Bootstrap Icons 1.11.1
- **Deployment**: Localhost (WSGI/StatReloader)

---

## 📊 Database Schema (Models)

### `Category` Model
| Field | Type | Description |
| :--- | :--- | :--- |
| `name` | CharField | The name of the category (e.g., "Clinical Ethics Cases") |

### `Post` Model
| Field | Type | Description |
| :--- | :--- | :--- |
| `title` | CharField | Headline of the shared material |
| `content` | TextField | Full body text/description |
| `link` | URLField | Optional external reference link |
| `category` | ForeignKey | Link to the Category model |
| `author` | ForeignKey | Link to the built-in Django User model |
| `created_at` | DateTimeField | Automatic timestamp of submission |
| `status` | CharField | Status: `pending`, `approved`, or `rejected` |

---

## 📂 Project Structure

```text
med_ethics_project/
│
├── medical_ethics/          # Project Configuration
│   ├── settings.py          # Core settings (apps, auth, static)
│   ├── urls.py              # Root URL routing
│   └── wsgi.py              # Web Server Gateway Interface
│
├── posts/                   # Main Application App
│   ├── templates/posts/     # HTML Templates (Home, Login, Register, etc.)
│   ├── models.py            # Database structure
│   ├── views.py             # Business logic & Page handling
│   ├── forms.py             # User and Post forms
│   ├── urls.py              # App-specific routing
│   └── admin.py             # Admin panel configuration
│
├── templates/               # Global Templates
│   └── base.html            # Core layout with Navbar and Footer
│
├── static/                  # Static Assets
│   ├── css/                 # Custom styling
│   └── js/                  # Interaction logic
│
├── manage.py                # Django CLI tool
└── README.md                # Project documentation
```

---

## 🚀 Setup & Installation

Follow these steps to run the project locally:

1. **Clone the project** and open the terminal in the root folder.
2. **Create a Virtual Environment**:
   ```powershell
   python -m venv venv
   ```
3. **Activate the Environment**:
   ```powershell
   .\venv\Scripts\activate
   ```
4. **Install Requirements**:
   ```powershell
   pip install django
   ```
5. **Prepare Database**:
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```
6. **Create Editor Account**:
   ```powershell
   python manage.py createsuperuser
   # Follow prompts to set username and password
   ```
7. **Start Server**:
   ```powershell
   python manage.py runserver
   ```

---

## 📖 User Manual (Step-by-Step)

### 1. As a Standard User
1. **Register** a new account and **Login**.
2. Visit **"Create Post"** to submit a new clinical ethics case.
3. Check **"My Posts"**; you will see your post marked as **Pending Review**. It is not yet visible on the Home Page.

### 2. As an Editor (Staff)
1. Login with your **Superuser** credentials.
2. Click on **"Editor Panel"** in the navbar.
3. Click **"Approve"** on any pending posts.
4. The post will now automatically appear in the **Approved Materials** list on the home page for everyone to see.

---

## 📓 Project Specification & Implementation Plan

### 1. System Architecture
The application is built using the **MVT (Model-View-Template)** architectural pattern provided by Django. 
- **Models**: Handle the data structure and database interactions via Django's ORM.
- **Views**: Contain the business logic, processing requests and returning responses.
- **Templates**: Provide the user interface using the Django Template Language (DTL).

### 2. Detailed Feature Implementation

#### A. User Account System
- **Why it is needed**: To identify authors and separate administrative privileges (Editors) from regular users.
- **How it works**: Uses `django.contrib.auth`. Passwords are hashed using PBKDF2.
- **Implementation**: Uses `UserRegisterForm` (extending `UserCreationForm`) and built-in `LoginView`.

#### B. Create Posts
- **Why it is needed**: To allow users to contribute new materials.
- **How it works**: A `ModelForm` collects post data. The `save(commit=False)` method is used to attach the current user as the author before committing to the database.
- **Status Logic**: Every new post is hardcoded to `status='pending'` in the view to prevent immediate public visibility.

#### C. Editor Approval System
- **Why it is needed**: Professional moderation and quality control.
- **Logic**: Staff users (`is_staff=True`) access a restricted dashboard. They can toggle the `status` field between `approved` and `rejected`.
- **Relationship**: The dashboard filters for `Post.objects.filter(status='pending')`.

#### D. UI/UX Design
- **Navbar**: Responsive header with conditional links (Login/Register for guests, Create Post/Profile for members).
- **Bootstrap Cards**: Used to display post snippets on the homepage with distinct badges for categories.
- **Typography**: Optimized for readability using standard sans-serif fonts and hierarchical headings.

### 3. Security Details
- **CSRF Tokens**: Every form includes a hidden CSRF token to prevent cross-site request forgery.
- **Decorator Protection**: Views like `create_post` and `editor_approval` are protected by `@login_required` and staff-status checks.
- **URL Protection**: Django's URL dispatcher ensures that only defined patterns are accessible.

---

## 📝 Task Distribution & AI Usage
- **Core Architecture**: Designed and implemented by Waleed with assistance from AI for boilerplate setup.
- **UI/UX Design**: Built by Zuhair Alnasser using Bootstrap components for a clean, modern medical aesthetic.
- **Workflow Logic**: Custom implementation of the pending-approval system using Django's model choices and view logic by Waleed.
- **AI Tools**: Used for code debugging, documentation generation, and UI polishing by both.

---
**Course**: Web Programming
**Project Name**: Medical Ethics Sharing Platform
**Year**: 2026
