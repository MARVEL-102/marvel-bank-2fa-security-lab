# Marvel Bank Authentication Security Lab

## Project Overview

The Marvel Bank Authentication Security Lab is a deliberately vulnerable web application developed for educational purposes as part of a cybersecurity practical project.

The application simulates a simple online banking authentication system that uses username/password authentication followed by Two-Factor Authentication (2FA).

The lab demonstrates how improper enforcement of two-factor authentication can allow an authenticated user to access a protected dashboard without completing the OTP verification process.

## Project Objective

The primary objective is to demonstrate, identify, and understand the security implications of improper 2FA enforcement in a web application.

Learners will practise:

- Understanding authentication workflows.
- Inspecting HTTP requests and responses.
- Using Burp Suite Community Edition to intercept web traffic.
- Identifying missing server-side authentication checks.
- Testing direct access to protected application routes.
- Understanding the impact of authentication bypass vulnerabilities.
- Applying appropriate security remediation.

## Vulnerability Demonstrated

**Improper Enforcement of Two-Factor Authentication (2FA)**

The application verifies a user's username and password but fails to enforce OTP verification before granting access to the dashboard.

An authenticated user can exploit this weakness by requesting the dashboard URL directly before completing the second authentication step.

**Testing technique:** Forced browsing / direct URL manipulation.

**Important:** The lab intentionally contains one primary vulnerability. Other authentication and database components are implemented to support the demonstration.

## Technologies Used

- Python 3
- Flask
- SQLite
- HTML5
- CSS3
- Burp Suite Community Edition
- Kali Linux
- Web browser

## Project Structure

```text
authentication-security-lab/
│
├── app.py
├── database/
│   └── database.py
│
├── documentation/
│   ├── challenge-guide.md
│   ├── installation-guide.md
│   ├── remediation-guide.md
│   └── solution-guide.md
│
├── screenshots/
│
├── static/
│   └── style.css
│
├── templates/
│   ├── dashboard.html
│   ├── login.html
│   ├── solution.html
│   └── verify_2fa.html
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/MARVEL-102/marvel-bank-2fa-security-lab.git
```

### 2. Enter the Project Directory

```bash
cd marvel-bank-2fa-security-lab
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the Application
####  Configure Demo Access

The application requires demo credentials before it can start.

Set the demo username and password:

```bash
export DEMO_USER='marveldemo'
export DEMO_PASSWORD='BankDemo@2026!'
```

Start the application:

```bash
python3 app.py
```

### 7. Access the Lab

Open your browser and visit:

```text
http://127.0.0.1:5000
```

When prompted for Basic Authentication, enter:

- **Username:** marveldemo
- **Password:** BankDemo@2026!


The SQLite database is initialized automatically when the application starts.

## Lab Credentials

The following fictional credentials are provided for testing:

| Field | Value |
|---|---|
| Username | marvel |
| Password | Password123 |
| Simulated OTP | 123456 |

These credentials are intended exclusively for this local educational environment.

## Challenge Instructions

1. Open the application in your browser.
2. Log in using the provided credentials.
3. Observe the two-factor authentication page.
4. Before submitting the OTP, attempt to access the dashboard directly.
5. Inspect the HTTP request and response using Burp Suite.
6. Identify the authentication weakness.
7. Document your findings and explain the security impact.

## Documentation

Additional project documentation is available in the `documentation/` directory:

- **Challenge Guide:** Instructions for attempting the lab.
- **Installation Guide:** Detailed setup instructions.
- **Solution Guide:** Technical explanation of the vulnerability and exploitation process.
- **Remediation Guide:** Recommended security fixes.

## Security Remediation

The vulnerability can be addressed by enforcing server-side two-factor authentication verification before granting access to protected resources.

For example:

```python
if not session.get("two_factor_verified"):
    return redirect(url_for("verify_2fa"))
```

This check should be implemented in the dashboard route before protected content is returned.

## Scope and Safety

This application was developed exclusively for cybersecurity education, testing, and demonstration.

- Run the application locally.
- Use only the fictional credentials provided.
- Do not expose the intentionally vulnerable application to public networks.
- Do not use the application to test systems without authorization.

## Author

**Marvelous Onyedika**

Tech4Youth Advanced ICT Skills Training Programme

Cybersecurity Track

## Disclaimer

This project is intentionally vulnerable and is not designed for production use. It must only be used in an isolated, controlled educational environment.
