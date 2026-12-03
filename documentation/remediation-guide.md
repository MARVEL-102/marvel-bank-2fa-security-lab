# Authentication Security Lab – Remediation Guide

## 1. Introduction

This guide explains how to identify and remediate the Improper Enforcement of Two-Factor Authentication (2FA) vulnerability demonstrated in the Authentication Security Lab.

The vulnerability allows a user who has successfully entered their username and password to access the protected dashboard without completing OTP verification.

## 2. Identifying the Vulnerability

The vulnerability exists in the dashboard route in `app.py`.

The original implementation checks whether the username exists in the session but does not verify whether the second authentication factor has been completed.

As a result, a user can directly request `/dashboard` without submitting an OTP.

## 3. Root Cause

The root cause is the absence of a server-side check for successful 2FA verification before granting access to the dashboard.

The application maintains a session variable named `two_factor_verified`, but the dashboard route does not enforce it.

## 4. Recommended Fix

Update the dashboard route to require both successful login and successful 2FA verification.

Use the following implementation:

```python
@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect(url_for("login"))

    if not session.get("two_factor_verified"):
        return redirect(url_for("verify_2fa"))

    return render_template("dashboard.html", username=session["username"])
```

## 5. Additional Security Recommendations

- Enforce 2FA verification on every protected route.
- Never rely on frontend controls alone to enforce authentication.
- Clear authentication session data when users log out.
- Use secure session configuration and a strong secret key.
- Use properly generated and validated OTPs in real applications.
- Avoid exposing sensitive account information before authentication is complete.

## 6. Testing the Fix

After applying the correction:

1. Restart the Flask application.
2. Log in using the test credentials.
3. Stop at the OTP verification page.
4. Attempt to access `/dashboard` directly.
5. Confirm that access is denied and the application redirects to OTP verification.
6. Enter the correct OTP.
7. Confirm that the dashboard becomes accessible.

## 7. Expected Security Behaviour

| Test | Expected Result |
|---|---|
| Access dashboard without logging in | Redirect to login |
| Log in but skip OTP | Redirect to OTP verification |
| Submit incorrect OTP | Access denied |
| Submit correct OTP | Dashboard accessible |

## 8. Conclusion

The vulnerability can be prevented by enforcing successful 2FA verification on the server before allowing access to protected resources.

Authentication and authorization checks should be applied consistently across all protected application routes.
