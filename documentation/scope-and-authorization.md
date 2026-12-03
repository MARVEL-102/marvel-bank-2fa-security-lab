# Scope and Authorization

## 1. Project Information

**Project Title:** Development of a Vulnerable Web Application for Two-Factor Authentication Security Assessment.

**Application Name:** Marvel Bank Authentication Security Lab

**Assessment Type:** Controlled Web Application Security Assessment and Penetration Testing.

**Environment:** Localhost (Kali Linux).

**Application URL:** http://127.0.0.1:5000

## 2. Assessment Objective

The objective of this assessment is to evaluate the authentication security of a deliberately vulnerable web application developed for educational purposes.

The assessment focuses on identifying, reproducing, understanding, and documenting improper enforcement of Two-Factor Authentication (2FA).

The project also demonstrates how security testing tools, particularly Burp Suite Community Edition, can be used to inspect HTTP requests and responses during web application security assessments.

## 3. Scope of Assessment

The assessment is limited to the locally developed Marvel Bank application.

The following application components are included:

- Login functionality.
- Username and password authentication.
- OTP verification process.
- Dashboard access control.
- Session-based authentication.
- HTTP request and response handling.

The primary security test focuses on whether a user can access the dashboard without completing OTP verification.

## 4. Authorized Testing Activities

The following activities are permitted within this laboratory:

- Application navigation and feature identification.
- Inspection of HTTP requests and responses.
- Authentication workflow testing.
- Testing valid and invalid login attempts.
- Testing valid and invalid OTP submissions.
- Direct URL access testing.
- Verification of the identified 2FA enforcement weakness.
- Documentation of findings and recommended remediation.

## 5. Out-of-Scope Activities

The following activities are excluded from this assessment:

- Testing real banking applications.
- Testing public websites or third-party systems.
- Accessing real customer information.
- Conducting destructive attacks.
- Performing denial-of-service attacks.
- Attempting unauthorized access to external systems.
- Testing vulnerabilities outside the defined laboratory scope.

## 6. Tools and Technologies

The assessment uses the following tools and technologies:

- Kali Linux: Testing operating system.
- Python 3: Application development.
- Flask: Web application framework.
- SQLite: Database management.
- HTML and CSS: Application interface.
- Burp Suite Community Edition: HTTP traffic inspection and security testing.
- Web browser: Application interaction and testing.
- Git and GitHub: Source code management and project submission.

## 7. Testing Environment

The application runs locally on the testing machine using the address:

`http://127.0.0.1:5000`

The environment is isolated from public production systems.

All accounts and information used in the application are fictional and created solely for educational testing.

## 8. Authorization Statement

This project is a self-developed educational security laboratory. The application was intentionally designed with one authentication-related vulnerability to provide a controlled environment for security assessment.

All testing activities are restricted to the application developed for this project.

No real banking systems, third-party applications, or unauthorized targets are involved.

## 9. Limitations

The assessment is limited to the functionality implemented in the laboratory application.

The OTP mechanism is simulated and does not represent a production-grade authentication service.

The findings should therefore be interpreted within the context of the laboratory environment rather than as an assessment of a real financial institution.

## 10. Conclusion

The defined scope ensures that all testing activities remain controlled, authorized, and focused on the project's educational objectives.

It also provides a clear boundary for the assessment and helps maintain responsible penetration-testing practices.
