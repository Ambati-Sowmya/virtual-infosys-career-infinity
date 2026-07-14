<img width="1918" height="975" alt="Screenshot 2026-07-14 184405" src="https://github.com/user-attachments/assets/9ee64444-6904-400f-bd6a-8d47ab4ed359" />
<img width="1918" height="968" alt="Screenshot 2026-07-14 184352" src="https://github.com/user-attachments/assets/faf19f97-0769-4936-af47-83a128cc033e" />
<img width="1495" height="741" alt="Screenshot 2026-07-14 131813" src="https://github.com/user-attachments/assets/60b40e28-125e-4609-8459-10332bc8a295" />
<img width="1487" height="738" alt="Screenshot 2026-07-14 131751" src="https://github.com/user-attachments/assets/8dbae241-f6e2-4c23-b86c-7a4d1cfc7e9c" />
# CareerInfinity: AI-Powered Career Intelligence Platform

Welcome to **CareerInfinity**, an advanced, AI-driven career guidance platform built using Django. This repository contains the source code for the platform, which is currently in its active development phase.

## 🚀 Features Implemented (Milestone 1)

This project currently features a robust, secure authentication and profile onboarding workflow with a premium, responsive UI.

1. **Custom Authentication System**
   - Built on a custom Django User model (`CustomUser`).
   - Uses Email as the primary identifier instead of a traditional username.
   - Secure password hashing and session management.

2. **Modern "Split-Screen" User Interface**
   - Custom-built HTML/CSS templates featuring a stunning split-screen aesthetic.
   - Dark-themed hero section with animated branding elements on the left, and clean, minimal interactive forms on the right.

3. **Strict Onboarding Workflow**
   - The system enforces a rigid onboarding pipeline: **Register → Login → Profile Creation → Dashboard**.
   - If a newly registered user logs in, the platform automatically detects if their profile is incomplete and restricts them to the Profile Creation screen.

4. **Extended User Profiles**
   - Captures rich data to drive AI recommendations:
     - **Current Status**: Student, Fresher, or Experienced Professional.
     - **Detailed Education & Experience**
     - **Skills & Areas of Interest**
   - **Resume Upload**: Includes a secure file-upload dropzone to parse and store PDF/DOCX resumes (configured via Django Media settings).

5. **Database Architecture**
   - The backend is configured to run on **MySQL**.
   - Uses `PyMySQL` as the database connector for maximum compatibility across environments.

## 🛠️ Technology Stack

- **Backend**: Python, Django 6.0
- **Database**: MySQL (via PyMySQL) / SQLite (Fallback)
- **Frontend**: HTML5, CSS3 (Vanilla, Custom Design System), FontAwesome Icons

## ⚙️ Local Setup Instructions

To run this project on your local machine, follow these steps:

### 1. Clone the repository
```bash
git clone https://github.com/Ambati-Sowmya/virtual-infosys-career-infinity.git
cd virtual-infosys-career-infinity
```

### 2. Set up the Virtual Environment
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install django PyMySQL
```

### 4. Database Configuration
By default, the project is configured to use SQLite for easy setup. If you wish to use MySQL:
1. Open `virtual_infosys/settings.py`.
2. Locate the `DATABASES` dictionary.
3. Uncomment the MySQL configuration block and insert your database credentials.

### 5. Run Migrations
Initialize the database tables:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Start the Development Server
```bash
python manage.py runserver
```
Visit `http://127.0.0.1:8000/` in your browser. You will be greeted by the Login page.

---
*Developed for the Virtual Infosys Company Project.*
