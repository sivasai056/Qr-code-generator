# QR Code Generator

## Project Description

QR Code Generator is a web application developed using Python Flask.

The application allows users to generate QR Codes for:

- Website URLs
- Google Drive Links
- Google Forms
- Google Sheets
- YouTube Links
- GitHub Repositories
- Any valid URL

The generated QR code can be downloaded and its details are stored in a SQLite database.

---

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite
- qrcode Library
- Pillow

---

## Project Structure

QR_Code_Generator/

app.py

config.py

backend/

frontend/

database/

requirements.txt

README.md

---

## Installation

### Clone the project

```bash
git clone <repository_url>
```

### Navigate to the project folder

```bash
cd QR_Code_Generator
```

### Create a virtual environment

```bash
python -m venv venv
```

### Activate the environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python app.py
```

---

## Features

- Generate QR Code
- Download QR Code
- Store QR History
- URL Validation
- Responsive User Interface

---

## Database

SQLite

Table Name:

```
qr_history
```

Columns:

- id
- original_link
- qr_image
- created_at

---

## Author

Sai