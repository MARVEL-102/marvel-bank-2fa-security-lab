# Application Feature Map

## 1. Introduction

The Marvel Bank Authentication Security Lab is a locally hosted web application developed to demonstrate authentication security and the consequences of improper Two-Factor Authentication (2FA) enforcement.

The application simulates a basic online banking authentication workflow in which users must provide a username and password before proceeding to OTP verification.

The feature map identifies the application's main pages, functions, authentication workflow and security-related components.

## 2. Application Pages and Features

### 2.1 Home Route (/)

**Purpose:** Serves as the application's entry point.

**Functionality:**
- Redirects visitors to the login page.
- Provides the starting point for the authentication process.

### 2.2 Login Page (/login)

**Purpose:** Authenticates users using their username and password.

**Functionality:**
- Accepts username and password input.
- Verifies submitted credentials against the SQLite database.
- Uses password hashing for password verification.
- Redirects successfully authenticated users to the OTP verification page.
- Displays an error message when credentials are invalid.
- Clears previous session data before establishing a new authenticated session.

### 2.3 Two-Factor Authentication Page (/verify-2fa)

**Purpose:** Simulates the second stage of authentication.

**Functionality:**
- Requires the user to have completed the initial login stage.
- Accepts a six-digit simulated OTP.
- Verifies the submitted OTP.
- Sets the `two_factor_verified` session variable after successful verification.
- Rejects incorrect OTP submissions.

### 2.4 Dashboard Page (/dashboard)

**Purpose:** Displays the authenticated user's dashboard.

**Functionality:**
- Checks whether a username exists in the session.
- Displays the user's dashboard information.
- Provides the lab completion notification when the intended vulnerability is successfully demonstrated.

**Security Observation:**

The dashboard checks for an authenticated username but does not enforce the completion of OTP verification.

This missing server-side authorization check is the intentionally introduced vulnerability in the application.

### 2.5 Solution Page (/solution)

**Purpose:** Provides technical information about the lab vulnerability.

**Functionality:**
- Displays the vulnerability explanation.
- Describes the exploitation process.
- Explains the root cause and potential security impact.
- Provides remediation recommendations.
- Includes a verification approach for the proposed fix.

Access is controlled by the lab completion session variable.

### 2.6 Logout Route (/logout)

**Purpose:** Terminates the current user session.

**Functionality:**
- Clears session information.
- Redirects the user to the login page.

## 3. Authentication Workflow

The application's intended authentication workflow is:

1. The user opens the application.
2. The application redirects the user to the login page.
3. The user submits a username and password.
4. The application validates the credentials.
5. Successful authentication redirects the user to OTP verification.
6. The user submits the simulated OTP.
7. Successful OTP verification sets the `two_factor_verified` session variable.
8. The application redirects the user to the dashboard.

## 4. Identified Security Weakness

The application intentionally fails to enforce OTP verification on the dashboard route.

Although the login process establishes an authenticated session, the dashboard does not check whether the `two_factor_verified` session variable is set to `True`.

As a result, an authenticated user can directly request the dashboard before completing OTP verification.

**Vulnerability:** Improper Enforcement of Two-Factor Authentication.

**Testing Technique:** Forced browsing through direct URL manipulation.

## 5. Application Technologies

The application uses the following technologies:

| Technology | Purpose |
|---|---|
| Python 3 | Backend programming |
| Flask | Web application framework |
| SQLite | User credential database |
| HTML5 | Web page structure |
| CSS3 | Interface styling |
| Burp Suite Community Edition | HTTP traffic interception and testing |
| Kali Linux | Local testing environment |

## 6. Conclusion

The feature map describes the major components and authentication workflow of the Marvel Bank Authentication Security Lab.

It also identifies the missing server-side 2FA verification check that forms the basis of the practical security assessment.
