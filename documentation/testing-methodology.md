# Testing Methodology

## 1. Introduction

This document describes the methodology used to assess the security of the Marvel Bank Authentication Security Lab.

The assessment focused on evaluating the application's authentication workflow, particularly the enforcement of Two-Factor Authentication (2FA).

The testing was conducted in a controlled local environment using authorized testing tools.

## 2. Testing Environment

The assessment was performed using the following environment:

| Component | Description |
|---|---|
| Operating System | Kali Linux |
| Backend Language | Python 3 |
| Web Framework | Flask |
| Database | SQLite |
| Browser | Burp Suite built-in browser |
| Intercepting Proxy | Burp Suite Community Edition |
| Target Application | Marvel Bank Authentication Security Lab |
| Target Address | http://127.0.0.1:5000 |

## 3. Scope of Testing

The assessment focused on the application's authentication and access-control workflow.

The following areas were examined:

- Username and password authentication.
- Two-Factor Authentication (2FA).
- Session handling.
- Access to the protected dashboard.
- Server responses to direct dashboard requests.

Only the locally hosted application was tested.

## 4. Testing Tools

### 4.1 Kali Linux

Used as the primary operating system for developing and testing the vulnerable application.

### 4.2 Burp Suite Community Edition

Used as an intercepting proxy to inspect HTTP requests and responses exchanged between the browser and the Flask application.

### 4.3 Web Browser

Used to interact with the application, submit authentication credentials and access application routes.

## 5. Testing Procedure

### Test 1: Normal Authentication

**Objective:** Determine whether the application correctly validates login credentials.

**Procedure:**

1. Open the application in the browser.
2. Enter the provided username and password.
3. Submit the login form.
4. Observe the application's response.

**Expected Result:**

Valid credentials should redirect the user to the OTP verification page, while invalid credentials should produce an error message.

### Test 2: Incorrect OTP Verification

**Objective:** Determine whether the application rejects an invalid OTP.

**Procedure:**

1. Log in using the provided credentials.
2. Enter an incorrect OTP.
3. Submit the verification form.
4. Observe the application's response.

**Expected Result:**

The application should reject the incorrect OTP and display an appropriate error message.

### Test 3: Direct Dashboard Access Before OTP Verification

**Objective:** Determine whether the dashboard enforces completion of the second authentication factor.

**Procedure:**

1. Log in using valid credentials.
2. Stop at the OTP verification page without submitting an OTP.
3. Configure Burp Suite to intercept browser traffic.
4. Send a direct request to `/dashboard`.
5. Forward the request to the application.
6. Inspect the HTTP response.

**Expected Result:**

The application should prevent access to the dashboard until successful OTP verification.

**Observed Result:**

During testing, the application returned a successful HTTP response and displayed the dashboard without requiring OTP verification.

This demonstrated the missing server-side 2FA enforcement check.

### Test 4: Dashboard Access After Valid OTP

**Objective:** Confirm that the normal authentication workflow remains functional.

**Procedure:**

1. Log in using valid credentials.
2. Submit the correct simulated OTP.
3. Observe the redirection to the dashboard.
4. Confirm that the dashboard loads successfully.

**Expected Result:**

A user who successfully completes both authentication stages should be granted dashboard access.

## 6. Vulnerability Identification

The assessment identified an authentication weakness in the dashboard route.

The application verified that a username existed in the session but did not verify that the user had completed the OTP stage.

This allowed an authenticated user to bypass the second authentication factor by requesting the dashboard directly.

**Identified Vulnerability:** Improper Enforcement of Two-Factor Authentication.

**Testing Technique:** Forced browsing through direct URL manipulation.

## 7. Evidence Collection

Screenshots and relevant HTTP request/response evidence were collected during testing.

The evidence is intended to demonstrate:

- Successful initial login.
- OTP verification behaviour.
- Rejection of incorrect OTP submissions.
- Direct dashboard access before OTP verification.
- Successful dashboard access after valid OTP verification.

Sensitive session information and authentication tokens should be removed or concealed before evidence is submitted or published.

## 8. Remediation Approach

The recommended remediation is to enforce server-side OTP verification before granting access to protected resources.

The dashboard route should check the `two_factor_verified` session variable and deny access when verification has not been completed.

## 9. Conclusion

The assessment successfully demonstrated how missing server-side 2FA enforcement can allow an authenticated user to access a protected resource without completing the second authentication factor.

The testing process provided practical experience in authentication testing, HTTP traffic interception, vulnerability validation and security remediation.
