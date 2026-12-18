# PC Part Picker

A Python-based desktop application that helps users select compatible PC components, build a custom PC, and receive their final component list with Amazon links through email.

## Features

- **Custom PC Recommendations:** When users click Build, they can choose their intended use (Gaming or Work) and preferred processor brand (Intel or AMD).
- **Component Suggestions:** Provides custom component suggestions based on the user's preferences during component selection.
- **CPU Compatibility:** Filters motherboard options according to the selected CPU brand.
- **Integrated Graphics Check:** Identifies whether the selected CPU has integrated graphics and asks whether the user still wants a dedicated GPU.
- **Component Selection:** Choose CPU, motherboard, RAM, GPU, storage, case and PSU.
- **Amazon Links:** Provides Amazon links for selected PC components.
- **Email PC Build:** Sends the final component list, including Amazon links, directly to the user's email.
- **Admin Panel:** Allows the administrator to open and edit the component CSV files through the application.
- **Admin Login:** Uses MySQL authentication to restrict access to the admin panel.

## Technologies Used

- Python
- Tkinter
- MySQL
- CSV
- SMTP (Email)

## Project Structure

```text
pc-part-picker/
│
├── Maincode.py
├── Email.py
├── database.sql
├── requirements.txt
├── README.md
├── final.txt
│
├── amd.csv
├── amdmobo.csv
├── case.csv
├── cpus.csv
├── gpu.csv
├── mobos.csv
├── psu.csv
├── ram.csv
├── storage.csv
│
├── logonew.png
└── logonew1.png
```

## Requirements

- Python 3.x
- MySQL Server
- Required Python packages

Install the required package using:

```bash
pip install -r requirements.txt
```

## Database Setup

1. Install and start MySQL Server.
2. Run the SQL commands in `database.sql` to create the database and login table.
3. Configure the database credentials using environment variables.

## Environment Variables

Configure the following environment variables on your system:

- `DB_HOST`
- `DB_USER`
- `DB_PASSWORD`
- `SENDER_EMAIL`
- `SENDER_PASSWORD`

These variables are used for database connectivity and email functionality.

## How to Run

1. Clone or download this repository.
2. Install the required dependencies.
3. Set up the MySQL database.
4. Configure the environment variables.
5. Run the main application:

```bash
python Maincode.py
```

## Screenshots

### Main Application
![Main Application](screenshots/main-window.png)

### Build Preferences
![Build Preferences](screenshots/preferences.png)

### Component Selection with Custom Suggestions
![Component Selection](screenshots/component-selection.png)

### Admin Panel
![Admin Panel](screenshots/admin-panel.png)

### CSV Editing
![CSV Editing](screenshots/csv-editing.png)

### Final PC Build
![Final Build](screenshots/final-build.png)

### Email with Amazon Links
![Email Example](screenshots/email-example.png)

## Note

The application requires a working MySQL connection for admin login and valid email credentials for sending the final component list.