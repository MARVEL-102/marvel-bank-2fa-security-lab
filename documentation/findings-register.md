# Security Assessment Findings Register

## Project
Development of a Vulnerable Web Application for Two-Factor Authentication Security Assessment

## Finding AUTH-01: Improper Enforcement of Two-Factor Authentication

**Severity:** Medium  
**Status:** Confirmed  
**Affected Endpoint:** `GET /dashboard`  
**Vulnerability Category:** Authentication and Access Control

### 1. Description

The application allows an authenticated user to access the dashboard without completing the Two-Factor Authentication (2FA) verification process.

Although the application requires users to provide a valid username and password before proceeding to the OTP verification page, the dashboard route does not properly enforce the second authentication factor.

An attacker with valid first-factor credentials can potentially bypass the OTP verification step by directly requesting the dashboard URL.

### 2. Preconditions

- The user must have valid login credentials.
- The user must have successfully completed the username and password stage.
- The OTP verification stage must not have been completed.

### 3. Steps to Reproduce

1. Open the Marvel Bank application in a browser.
2. Log in using the provided laboratory credentials.
3. Stop at the Two-Factor Authentication verification page.
4. Open Burp Suite and intercept the application's HTTP traffic.
5. Send a direct request to the dashboard endpoint:

   `GET /dashboard`

6. Forward the request and examine the server response.

### 4. Expected Result

The application should prevent access to the dashboard until the user successfully completes the OTP verification process.

The user should be redirected to the 2FA verification page or receive an appropriate access-denied response.

### 5. Actual Result

The application returns:

`HTTP/1.1 200 OK`

The dashboard is displayed even though the OTP verification process has not been completed.

This confirms that the application does not properly enforce the second authentication factor on the dashboard endpoint.

### 6. Root Cause

The root cause is the absence of a server-side 2FA verification check in the dashboard route.

The application checks whether a username exists in the session but does not verify whether the session contains a successful 2FA verification status before granting dashboard access.

### 7. Potential Security Impact

An attacker who obtains valid first-factor credentials could bypass the second authentication factor and access protected dashboard content.

In a real banking application, this could expose sensitive account information or protected functionality, depending on what the dashboard provides.

No real banking information or financial transactions were involved in this controlled laboratory exercise.

### 8. Recommended Remediation

The application should enforce 2FA verification on the server side before granting access to protected resources.

The dashboard route should be updated to include the following check:

```python
if not session.get("two_factor_verified"):
    return redirect(url_for("verify_2fa"))
```

This check should be placed after confirming that the user has an authenticated session and before rendering the dashboard.

All other protected endpoints should also enforce the appropriate authentication requirements.

### 9. Retesting Procedure

After applying the recommended fix, perform the following tests:

- Attempt to access the dashboard without logging in. Access should be denied.
- Log in with valid credentials but do not submit the OTP. Access to the dashboard should be denied.
- Submit the correct OTP. The dashboard should become accessible.
- Submit an incorrect OTP. The application should reject the verification attempt.

### 10. Evidence

The following evidence should be attached to the final assessment report:

- Screenshot of the login page.
- Screenshot showing the application at the OTP verification stage.
- Burp Suite screenshot showing the direct `GET /dashboard` request.
- Burp Suite screenshot showing the `HTTP/1.1 200 OK` response.
- Screenshot showing the dashboard accessible before OTP verification.

All screenshots must be reviewed to ensure passwords, session cookies, and other sensitive values are not exposed.

### 11. Assessment Limitations

This assessment was performed against a deliberately vulnerable application running locally in an isolated laboratory environment.

The OTP value is simulated for educational purposes. The assessment does not represent a test of a real banking application or production authentication system.

### 12. Conclusion

The assessment confirmed one security vulnerability: improper enforcement of Two-Factor Authentication.

The vulnerability was successfully reproduced by requesting the dashboard endpoint before completing OTP verification.

Implementing server-side 2FA verification checks on protected routes will prevent this bypass and strengthen the application's authentication process.
