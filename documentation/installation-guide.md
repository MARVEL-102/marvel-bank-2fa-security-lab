# Marvel Bank – Authentication Security Lab
## Installation and Setup Guide

### 1. Introduction

This guide explains how to install, configure and run the Marvel Bank Authentication Security Lab on a local machine.

The application was developed as a cybersecurity training environment for studying Two-Factor Authentication (2FA) security and identifying authentication bypass vulnerabilities.

The lab is intended for educational and authorized testing purposes only.

### 2. Requirements

Before installing the application, ensure that you have the following:

- Kali Linux or another Linux-based operating system.
- Python 3.
- Git.
- A web browser.
- Burp Suite Community Edition.
- An active internet connection for downloading the project and dependencies.

### 3. Install Required Packages

Open your terminal and update your package list:

```bash
sudo apt update
```

Install Python, the virtual environment package and Git:

```bash
sudo apt install python3 python3-venv python3-pip git -y
```

Verify that Python is installed:

```bash
python3 --version
```

Verify that Git is installed:

```bash
git --version
```

### 4. Download the Project

Clone the project repository from GitHub:

```bash
git clone YOUR-GITHUB-REPOSITORY-URL
```

Replace `YOUR-GITHUB-REPOSITORY-URL` with the actual repository URL.

Navigate into the downloaded project directory:

```bash
cd authentication-security-lab
```

### 5. Create a Virtual Environment

Create a Python virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

```bash
source venv/bin/activate
```

The terminal should now display `(venv)` to indicate that the environment is active.

### 6. Install Project Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

The application uses Flask as its web framework.

### 7. Start the Application

From the project root directory, run:

```bash
python3 app.py
```

The application should start on:

```text
http://127.0.0.1:5000
```

Open the address in your web browser to access the Marvel Bank login page.

### 8. Lab Credentials

Use the following credentials to access the training application:

- Username: marvel
- Password: Password123
- Test OTP: 123456

These are fictional training credentials and must only be used within this lab.

### 9. Accessing the Lab

After opening the application:

1. Review the lab objective and guidelines.
2. Read the Solution Guide provided on the login page.
3. Enter the supplied username and password.
4. Observe the Two-Factor Authentication verification page.
5. Use Burp Suite Community Edition to investigate the application's authentication process.
6. Attempt to complete the lab challenge.
7. After successfully solving the challenge, use the View Solution button to access the detailed explanation.

### 10. Stopping the Application

To stop the Flask application, return to the terminal and press:

```text
CTRL + C
```

To deactivate the virtual environment, run:

```bash
deactivate
```

### 11. Troubleshooting

**Problem: Python command not found**

Check whether Python 3 is installed:

```bash
python3 --version
```

**Problem: Flask module not found**

Activate the virtual environment and reinstall the dependencies:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

**Problem: Port 5000 is already in use**

Stop any other application using port 5000 before starting this lab.

**Problem: Application cannot find the database**

Ensure that you are running `app.py` from the project root directory:

```bash
cd authentication-security-lab
python3 app.py
```

The application initializes its SQLite database when it starts.

### 12. Security Notice

This application intentionally contains a Two-Factor Authentication enforcement vulnerability for cybersecurity education.

Run the application locally in an isolated training environment.

Do not expose the vulnerable application to the public internet or use it to test systems without authorization.

### 13. Conclusion

Following this guide allows students and instructors to install and run the Marvel Bank Authentication Security Lab locally.

The lab provides a practical environment for investigating authentication security, testing 2FA enforcement and understanding secure web application development.
