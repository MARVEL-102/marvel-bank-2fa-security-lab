# TECH4YOUTH ADVANCED ICT SKILLS TRAINING PROGRAMME

## CYBERSECURITY CAPSTONE PROJECT REPORT

### Project Title
**Development of a Vulnerable Web Application for Two-Factor Authentication Security Assessment**

**Learner's Name:** Nnaji Marvelous Onyedika

**Programme:** Tech4Youth Advanced ICT Skills Training Programme

**Training Track:** Cybersecurity Operations

**Learning Centre:** ESUT Agbani ICT HUB

**Tutor:** Agbai Chinonso Kalu

**Submission Date:** 10 December 2026

---
## 1. Executive Summary

This project involved the development and security assessment of a deliberately vulnerable web application called **Marvel Bank 2FA Security Lab**. The application was built in a controlled local environment to demonstrate and investigate an authentication security weakness involving improper enforcement of Two-Factor Authentication (2FA).

The main objective was to develop a functional web application with a simulated login and OTP verification process, then assess whether the application correctly enforced the second authentication factor before granting access to a protected dashboard.

The application was developed using Python 3 and the Flask framework, with HTML and CSS for the user interface and SQLite for database storage. Burp Suite Community Edition was used to intercept and examine HTTP requests and responses during testing.

During the assessment, a security weakness was confirmed in the dashboard access-control mechanism. Although the application required users to complete OTP verification during the normal login process, the dashboard route did not independently verify that the second authentication factor had been completed. By directly requesting the `/dashboard` endpoint before submitting the OTP, access to the dashboard was successfully obtained.

The assessment demonstrated that authentication workflows must be enforced on the server side. Redirecting users to an OTP page is not sufficient if protected routes do not independently check the user's 2FA verification status.

The identified weakness was documented as **AUTH-01: Improper Enforcement of Two-Factor Authentication**. The report includes the testing methodology, supporting screenshots, technical analysis, potential impact, and recommended remediation.

The project was conducted entirely within a locally hosted, controlled laboratory environment using fictional account information. No real banking systems, customer accounts, or third-party services were targeted.
## 2. Background and Project Objectives

### 2.1 Background

Authentication is an important component of web application security because it ensures that only legitimate users can access protected resources. Many applications use Two-Factor Authentication (2FA) as an additional security layer alongside usernames and passwords.

Two-Factor Authentication requires users to provide a second verification factor after successfully submitting their primary login credentials. This additional step helps reduce the risk of unauthorized access when a password has been compromised.

However, implementing an OTP verification page does not automatically make an application secure. The application must also enforce the verification requirement on the server side whenever a user attempts to access a protected resource.

This project was developed to demonstrate how improper enforcement of 2FA can create an authentication bypass condition. A fictional banking application, Marvel Bank 2FA Security Lab, was built from scratch and intentionally configured with one authentication weakness for controlled security testing.

### 2.2 General Objective

The general objective of this project was to develop and assess a deliberately vulnerable web application to demonstrate the security risks associated with improper enforcement of Two-Factor Authentication.

### 2.3 Specific Objectives

The specific objectives were to:

1. Design and develop a functional web application with a simulated username and password authentication process.
2. Implement a simulated OTP verification stage as the second authentication factor.
3. Create a protected dashboard containing a deliberately introduced 2FA enforcement weakness.
4. Map the application's main routes and authentication workflow.
5. Use Burp Suite Community Edition to intercept and inspect HTTP requests and responses.
6. Test normal authentication, invalid OTP handling, and direct access to the dashboard before OTP verification.
7. Confirm and document the identified vulnerability using reproducible testing evidence.
8. Explain the potential security impact of the weakness and recommend appropriate remediation measures.

### 2.4 Project Significance

The project demonstrates the importance of server-side access control and proper authentication-state management. It also provides practical experience in web application development, HTTP traffic inspection, vulnerability validation, penetration-testing documentation, and security remediation.
## 3. Scope and Authorization

### 3.1 Assessment Scope

The assessment focused on the security of the self-developed Marvel Bank 2FA Security Lab web application.

The application was intentionally designed with a single authentication-related vulnerability involving improper enforcement of Two-Factor Authentication.

The assessment covered the following components:

- User login functionality.
- Simulated OTP verification.
- Session-based authentication.
- Protected dashboard access.
- Direct access to application routes.
- HTTP request and response handling.

### 3.2 Target Environment

The application was hosted locally on the Kali Linux virtual machine using the Flask development server.

**Target URL:** http://127.0.0.1:5000

**Primary Target Endpoint:** GET /dashboard

### 3.3 Authorization

The application was developed by the learner specifically for this educational security assessment. All testing activities were performed against the learner's own application within a controlled local laboratory environment.

No real banking systems, production applications, third-party websites, or unauthorized systems were targeted.

### 3.4 Testing Boundaries

The assessment was limited to non-destructive testing of the application's authentication workflow and access-control behaviour.

The following activities were excluded:

- Attacks against public or third-party systems.
- Real financial transactions.
- Collection of real customer information.
- Destructive testing or denial-of-service activities.
- Testing outside the defined local laboratory environment.

### 3.5 Limitations

The application uses a simulated OTP value for demonstration purposes and does not integrate with a real OTP delivery service.

The assessment focused specifically on the enforcement of the second authentication factor at the dashboard endpoint. It was not intended to represent a complete security audit of a production banking application.
## 4. Environment and Tools Used

### 4.1 Operating Environment

The project was developed and tested within a Kali Linux virtual machine running on VMware Workstation.

The application was hosted locally using the Flask development server to ensure that all testing activities remained within a controlled laboratory environment.

**Development Environment:**

- Operating System: Kali Linux
- Virtualization Platform: VMware Workstation
- Programming Language: Python 3
- Web Framework: Flask
- Database: SQLite
- Frontend Technologies: HTML5 and CSS3
- Application Address: http://127.0.0.1:5000

### 4.2 Tools and Technologies

The following tools and technologies were used during the project:

**1. Python 3**

Python was used as the primary programming language for developing the application's backend functionality, authentication workflow, session management, and routing.

**2. Flask**

Flask was used as the web framework for creating the application's routes, handling HTTP requests, managing sessions, and rendering HTML templates.

**3. SQLite**

SQLite was used to store the application's user account information. Passwords were stored as hashes using Werkzeug's password-hashing functionality.

**4. HTML5 and CSS3**

HTML and CSS were used to develop and style the application's login page, OTP verification page, dashboard, and solution guide.

**5. Burp Suite Community Edition**

Burp Suite was used to intercept and inspect HTTP requests and responses. It helped demonstrate how directly requesting the dashboard endpoint before completing OTP verification could bypass the intended authentication workflow.

**6. Web Browser**

A web browser was used to access the locally hosted application, interact with its authentication pages, and observe application behaviour during testing.

**7. Git and GitHub**

Git was used for version control, while GitHub was used to host the project repository and make the application and its documentation available for cloning and review.

### 4.3 Project Repository

The completed project was uploaded to GitHub.

**Repository:** https://github.com/MARVEL-102/marvel-bank-2fa-security-lab

The repository contains the application source code, documentation, installation instructions, solution guide, remediation guide, and testing screenshots.
## 5. Testing Methodology

### 5.1 Assessment Approach

A structured testing approach was followed to evaluate the authentication and access-control behaviour of the Marvel Bank 2FA Security Lab.

The assessment involved understanding the application's authentication workflow, inspecting HTTP traffic, performing controlled test cases, validating the identified weakness, and documenting the results.

All tests were conducted against the locally hosted application.

### 5.2 Application Mapping

The application's main routes and functions were identified before testing.

The following endpoints were examined:

| Endpoint | Function |
|---|---|
| `/` | Redirects users to the login page |
| `/login` | Handles username and password authentication |
| `/verify-2fa` | Handles OTP verification |
| `/dashboard` | Displays the protected user dashboard |
| `/solution` | Displays the lab solution after successful challenge completion |
| `/logout` | Clears the current session |

### 5.3 HTTP Traffic Inspection

Burp Suite Community Edition was used to intercept and inspect HTTP traffic generated while interacting with the application.

Particular attention was given to the request sent to the `/dashboard` endpoint and the server's response before OTP verification had been completed.

The inspection helped establish whether the server properly enforced the second authentication factor.

### 5.4 Test Cases

Four test cases were performed during the assessment.

**Test Case 1: Normal Login Authentication**

- Action: Submitted the valid demonstration username and password.
- Expected Result: The application should accept the credentials and redirect the user to the OTP verification page.
- Observed Result: The application accepted the credentials and displayed the OTP verification page.
- Status: Passed.

**Test Case 2: Invalid OTP Verification**

- Action: Submitted an incorrect OTP.
- Expected Result: The application should reject the incorrect OTP and prevent normal progression to the dashboard.
- Observed Result: The application displayed an invalid OTP message.
- Status: Passed.

**Test Case 3: Direct Dashboard Access Before OTP Verification**

- Action: After completing the first authentication factor, the dashboard endpoint was requested directly before submitting the OTP.
- Expected Result: The application should deny access to the dashboard until successful OTP verification.
- Observed Result: The application returned a successful HTTP response and displayed the dashboard without requiring OTP verification.
- Status: Failed (security weakness confirmed).

**Test Case 4: Dashboard Access After Valid OTP Verification**

- Action: Completed the normal login process and submitted the correct demonstration OTP.
- Expected Result: The application should grant access to the dashboard after successful verification.
- Observed Result: The application allowed access to the dashboard.
- Status: Passed.

### 5.5 Vulnerability Validation

The third test case confirmed that the dashboard route checked whether a user had completed the primary login process but did not independently enforce the second authentication factor.

The issue was reproduced by requesting the `/dashboard` endpoint before submitting the OTP.

Burp Suite evidence showed that the server returned an HTTP 200 OK response instead of denying access or redirecting the user to complete OTP verification.

This confirmed the presence of an improper 2FA enforcement weakness.

### 5.6 Evidence Collection

Screenshots were captured to document the application's normal behaviour, OTP verification process, HTTP traffic inspection, successful 2FA bypass, and rejection of an invalid OTP.

These screenshots were saved in the project's `screenshots/` directory and are referenced in the results and evidence section of this report.
## 6. Results and Evidence

### 6.1 Summary of Assessment Results

The assessment identified one confirmed security vulnerability involving improper enforcement of Two-Factor Authentication.

Four test cases were performed to evaluate the application's authentication workflow.

| Test Case | Description | Result |
|---|---|---|
| TC-01 | Normal username and password authentication | Passed |
| TC-02 | Rejection of an incorrect OTP | Passed |
| TC-03 | Direct dashboard access before OTP verification | Failed – Vulnerability confirmed |
| TC-04 | Dashboard access after successful OTP verification | Passed |

The results demonstrate that the application's normal authentication workflow functioned as expected, but its dashboard access-control mechanism did not properly enforce the second authentication factor.

### 6.2 Identified Vulnerability

**Finding Reference:** AUTH-01

**Vulnerability Name:** Improper Enforcement of Two-Factor Authentication

**Affected Endpoint:** GET /dashboard

**Severity:** Medium (within the context of this educational laboratory).

**Status:** Confirmed.

The dashboard route checked whether the user had an authenticated session but did not verify that the OTP authentication stage had been completed.

Consequently, a user who had successfully submitted their username and password could access the dashboard directly without completing the second authentication factor.

### 6.3 Evidence Collected

Five screenshots were captured during the practical assessment.

The screenshots are stored in the project's `screenshots/` directory.

| Evidence | Screenshot Filename | Description |
|---|---|---|
| Evidence 1 | `01-login-page.png` | Shows the Marvel Bank login page and challenge information. |
| Evidence 2 | `02-otp-verification.png` | Shows the OTP verification stage. |
| Evidence 3 | `03-burp-request-and-response.png` | Shows the dashboard HTTP request and the successful server response in Burp Suite. |
| Evidence 4 | `04-successful-2fa-bypass.png` | Shows successful access to the dashboard before OTP verification. |
| Evidence 5 | `05-invalid-otp-rejection.png` | Shows the application's rejection of an incorrect OTP. |

### 6.4 Interpretation of Evidence

The login and OTP screenshots demonstrate that the application implemented a two-stage authentication workflow.

The Burp Suite screenshot and successful bypass screenshot provide evidence that the dashboard could be accessed before the second authentication factor was verified.

The invalid OTP screenshot demonstrates that the OTP verification function rejected an incorrect value during normal use.

Together, these results support the conclusion that the primary issue was not the absence of an OTP verification page, but the failure to enforce OTP verification at the protected dashboard endpoint.
## 7. Analysis of Findings

### 7.1 Finding AUTH-01: Improper Enforcement of Two-Factor Authentication

**Severity:** Medium (laboratory assessment)

**Status:** Confirmed

**Affected Component:** Dashboard authentication and access-control mechanism.

**Affected Endpoint:** GET /dashboard

### 7.2 Description

The assessment identified an authentication weakness in the Marvel Bank 2FA Security Lab application.

The application required users to submit a valid username and password before proceeding to OTP verification. However, the dashboard endpoint did not independently confirm that the OTP verification process had been successfully completed.

This allowed a user with a valid primary authentication session to access the dashboard by requesting its URL directly before submitting the OTP.

The weakness demonstrated that the application relied on the normal navigation process instead of consistently enforcing the complete authentication requirement on the server side.

### 7.3 Technical Root Cause

The root cause was identified in the dashboard route within `app.py`.

The route checked whether the username existed in the Flask session:

```python
if "username" not in session:
    return redirect(url_for("login"))
```

However, it did not enforce the additional condition:

```python
if not session.get("two_factor_verified"):
    return redirect(url_for("verify_2fa"))
```

As a result, the application granted access to the dashboard when the primary login session existed, even if the second authentication factor had not been verified.

### 7.4 Exploitation Technique

The vulnerability was demonstrated through direct URL access, also known as forced browsing.

After submitting valid primary login credentials, the application normally redirected the user to the OTP verification page.

Instead of submitting the OTP, the dashboard endpoint was requested directly through the browser and inspected using Burp Suite Community Edition.

The server returned an HTTP 200 OK response and displayed the dashboard.

This demonstrated that the second authentication factor was not properly enforced at the protected endpoint.

### 7.5 Potential Security Impact

If a similar weakness existed in a real financial application, an attacker who obtained valid primary login credentials could potentially bypass the additional authentication step.

Depending on the functionality and information protected by the dashboard, this could expose sensitive account information or allow unauthorized access to protected features.

Potential consequences include:

- Unauthorized access to protected user resources.
- Exposure of sensitive account information.
- Weakening of the security provided by Two-Factor Authentication.
- Increased risk of account compromise.

No real financial information or transactions were involved in this laboratory exercise.

### 7.6 Severity Assessment

The finding was classified as Medium within the context of this educational laboratory.

The first authentication factor was still required, and the demonstrated impact was limited to access within the fictional application.

However, in a real banking environment, the severity could be High or Critical depending on the sensitivity of the exposed information and the actions available to an unauthorized user.

### 7.7 Finding Conclusion

The assessment confirmed that the dashboard endpoint failed to enforce successful OTP verification before granting access.

The vulnerability was reproducible and supported by the captured Burp Suite request and response.

The finding demonstrates the importance of validating authentication state independently on every protected server-side route.
## 8. Recommendations and Remediation

### 8.1 Recommended Security Fix

The identified vulnerability can be addressed by enforcing successful Two-Factor Authentication on the server side before granting access to protected resources.

Every protected route should verify that the user has completed both the primary authentication process and the second authentication factor.

The dashboard route should not rely solely on the presence of a username in the session.

### 8.2 Recommended Code Correction

The vulnerable dashboard route contained a check for the user's primary authentication session but did not verify the 2FA status.

The following code demonstrates the recommended correction:

```python
@app.route("/dashboard")
def dashboard():

    if "username" not in session:
        return redirect(url_for("login"))

    if not session.get("two_factor_verified"):
        return redirect(url_for("verify_2fa"))

    return render_template(
        "dashboard.html",
        username=session["username"],
        lab_solved=session.get("lab_solved", False)
    )
```

This correction ensures that a user must complete OTP verification before accessing the dashboard.

### 8.3 Additional Security Recommendations

The following security practices are recommended:

1. **Server-Side Authentication Enforcement:** All protected application routes should independently verify the user's authentication and 2FA status.

2. **Secure Session Management:** Session information should be protected using a strong, unpredictable secret key and appropriate cookie security settings.

3. **Secure OTP Implementation:** Production applications should use properly generated, time-limited, single-use OTPs rather than hardcoded demonstration values.

4. **Session Expiration:** Authentication sessions should expire after an appropriate period of inactivity.

5. **Logout Functionality:** Logging out should invalidate the user's authenticated session and remove associated authentication state.

6. **Access-Control Testing:** Protected routes should be tested directly to ensure that authentication requirements cannot be bypassed through URL manipulation.

### 8.4 Verification After Remediation

After applying the recommended correction, the following retests should be performed:

- Attempt to access `/dashboard` without logging in. Access should be denied.
- Log in with valid credentials but do not submit the OTP. Access to `/dashboard` should be denied or redirected to OTP verification.
- Submit an incorrect OTP. Access should remain denied.
- Submit the correct OTP. Access to the dashboard should be granted.

The remediation should be considered successful only when these tests produce the expected results.

### 8.5 Remediation Conclusion

The identified weakness resulted from the absence of a server-side 2FA verification check in the dashboard route.

Adding this check addresses the confirmed vulnerability by ensuring that access to the protected dashboard is granted only after successful completion of both authentication factors.
## 9. Conclusion and Personal Reflection

### 9.1 Conclusion

This project successfully demonstrated the development and security assessment of a deliberately vulnerable web application designed to investigate improper enforcement of Two-Factor Authentication.

The Marvel Bank 2FA Security Lab was developed using Python, Flask, SQLite, HTML, and CSS. The application implemented a simulated username and password authentication process followed by OTP verification.

During the assessment, four test cases were conducted to evaluate the application's authentication workflow. The tests confirmed that normal login functionality and invalid OTP rejection worked as expected. However, direct access to the dashboard before OTP verification exposed a weakness in the application's server-side access-control mechanism.

The identified vulnerability, AUTH-01: Improper Enforcement of Two-Factor Authentication, was documented with supporting screenshots, technical analysis, potential impact, and recommended remediation.

The project provided practical experience in developing web applications, understanding authentication mechanisms, inspecting HTTP traffic with Burp Suite, validating security weaknesses, and preparing professional penetration-testing documentation.

### 9.2 Personal Reflection and Lessons Learned

Working on this project improved my understanding of web application security and the importance of properly implementing authentication controls.

One of the most important lessons I learned was that displaying an OTP verification page does not guarantee that an application is secure. Every protected endpoint must independently enforce the required authentication conditions on the server side.

I also gained practical experience using Burp Suite Community Edition to intercept and inspect HTTP requests and responses. This helped me understand how security testers can identify weaknesses that may not be obvious during normal application use.

Developing the application from scratch also strengthened my knowledge of Python, Flask, SQLite, HTML, CSS, and session management.

The project involved challenges during application development, troubleshooting, testing, documentation, and GitHub deployment. Working through these challenges improved my problem-solving skills and confidence in practical cybersecurity activities.

Overall, this project strengthened my interest in cybersecurity, particularly web application security assessment and penetration testing.

### 9.3 Future Improvements

Although the project achieved its main objective, future improvements could include:

- Implementing a secure, time-based OTP mechanism.
- Adding automated tests for authentication and access-control requirements.
- Introducing more detailed security logging.
- Improving session expiration and cookie security settings.
- Expanding the application with additional security features while keeping the original vulnerability isolated for educational purposes.
## 10. References and Appendices

### 10.1 References

The following technical documentation and security resources informed the development, testing, and documentation of this project:

1. OWASP Foundation. *Authentication Cheat Sheet*. Guidance on secure authentication implementation and authentication controls.

2. Pallets Projects. *Flask Documentation*. Reference material for Flask application development, routing, request handling, and session management.

3. PortSwigger. *Burp Suite Documentation*. Reference material for intercepting, inspecting, and analyzing HTTP requests and responses.

4. Python Software Foundation. *Python 3 Documentation*. Reference material for Python programming and application development.

5. SQLite Consortium. *SQLite Documentation*. Reference material for database creation, queries, and data storage.

### 10.2 Appendix A: Project Screenshots

The following screenshots provide visual evidence of the application's functionality and the security assessment:

- A1: `01-login-page.png` — Application login page.
- A2: `02-otp-verification.png` — OTP verification interface.
- A3: `03-burp-request-and-response.png` — Burp Suite request and response inspection.
- A4: `04-successful-2fa-bypass.png` — Successful demonstration of the 2FA bypass.
- A5: `05-invalid-otp-rejection.png` — Rejection of an incorrect OTP.

All screenshots are available in the project's `screenshots/` directory.

### 10.3 Appendix B: Project Source Code

The complete application source code is available in the GitHub repository.

**Repository Name:** marvel-bank-2fa-security-lab

The repository contains:

- Flask application source code.
- SQLite database initialization module.
- HTML templates and CSS stylesheets.
- Installation instructions.
- Challenge and solution guides.
- Remediation documentation.
- Testing methodology and findings register.
- Assessment screenshots.

### 10.4 Appendix C: Project Documentation

The following supporting documents were prepared as part of the project:

1. Application Feature Map.
2. Scope and Authorization Document.
3. Testing Methodology.
4. Findings Register.
5. Installation Guide.
6. Challenge Guide.
7. Solution Guide.
8. Remediation Guide.

### 10.5 Final Statement

This project was developed for educational and cybersecurity training purposes. The application is intentionally vulnerable and should only be used within an authorized, controlled laboratory environment. It is not intended for production or real banking operations.
