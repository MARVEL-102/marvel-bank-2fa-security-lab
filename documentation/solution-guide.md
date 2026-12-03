# Authentication Security Lab – Solution Guide

## Lab Title
Improper Enforcement of Two-Factor Authentication (2FA)

## Lab Objective
The objective of this lab is to identify and exploit an authentication weakness that allows an authenticated user to access a protected dashboard without completing the required Two-Factor Authentication (2FA) process.

## Vulnerability Description
The application contains an improper 2FA enforcement vulnerability.

After a user successfully submits their username and password, the application redirects them to a second authentication stage requiring a six-digit OTP.

However, the dashboard endpoint checks only whether the user has logged in. It does not verify whether the user has successfully completed the second authentication stage.

This allows an attacker to bypass the OTP verification process by directly requesting the dashboard endpoint.

## Lab Credentials

- Username: `marvel`
- Password: `Password123`
- Simulated OTP: `123456`

## Solution: Exploiting the Vulnerability

### Step 1: Access the Application

Open the lab in your browser:

`http://127.0.0.1:5000`

### Step 2: Log In

Enter the supplied username and password.

Submit the login form.

The application redirects you to the Two-Factor Authentication page.

### Step 3: Do Not Enter the OTP

Stop at the OTP verification page.

Do not submit the verification code.

### Step 4: Bypass the 2FA Verification

Manually change the browser URL to:

`http://127.0.0.1:5000/dashboard`

Press Enter.

### Step 5: Observe the Result

The application displays the dashboard even though the OTP verification process was never completed.

This confirms that the dashboard endpoint does not properly enforce the second authentication factor.

## Burp Suite Verification

1. Open Burp Suite Community Edition.
2. Launch the Burp browser.
3. Visit the local application.
4. Log in using the supplied credentials.
5. Stop at the OTP verification page.
6. Manually request `/dashboard`.
7. Open Burp Suite's HTTP history.
8. Locate the `GET /dashboard` request.
9. Inspect the server response.

An HTTP `200 OK` response containing the dashboard confirms that the protected resource was accessible without completing 2FA.

## Root Cause

The vulnerability exists because the dashboard route checks whether a username exists in the session but does not check whether the `two_factor_verified` session variable is true.

The missing authorization check allows users to access the protected dashboard before completing the second authentication factor.

## Impact

An attacker who obtains valid username and password credentials may bypass the additional authentication layer and access protected account information.

This weakens the security benefit provided by Two-Factor Authentication.

## Remediation

The dashboard route must verify both successful password authentication and successful 2FA verification before granting access.

A corrected implementation is:

```python
@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect(url_for("login"))

    if not session.get("two_factor_verified"):
        return redirect(url_for("verify_2fa"))

    return render_template("dashboard.html", username=session["username"])
```

The application should also clear authentication-related session data when a user logs out.

## Verification After Remediation

After applying the fix:

1. Restart the Flask application.
2. Log in with the supplied credentials.
3. Stop at the OTP verification page.
4. Manually request `/dashboard`.
5. Confirm that the application redirects you to the OTP verification page.
6. Enter the correct OTP.
7. Confirm that the dashboard becomes accessible.

The vulnerability is considered fixed when users cannot access the dashboard without successfully completing both authentication stages.

## Conclusion

The lab demonstrates how improper enforcement of Two-Factor Authentication can allow an authenticated user to bypass an additional security layer through direct URL manipulation.

The issue can be prevented by enforcing server-side 2FA verification on every protected route.
