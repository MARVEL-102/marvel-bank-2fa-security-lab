# Authentication Security Lab

## Lab Title
Two-Factor Authentication Bypass

## Difficulty
Apprentice

## Lab Objective
Gain access to the Marvel Bank dashboard without completing the Two-Factor Authentication (2FA) verification process.

## Lab Description
Marvel Bank uses a login system that requires users to authenticate with their username and password before completing a second verification step using a six-digit OTP.

Although the application appears to enforce two-factor authentication, a weakness in its authentication process may allow access to protected resources without completing the second verification stage.

Your task is to investigate the authentication process and determine whether the dashboard can be accessed without successfully verifying the OTP.

## Your Task
Access the protected dashboard without entering the correct OTP.

## Lab Environment
- Application: Marvel Bank
- Platform: Local Kali Linux environment
- Browser: Firefox or Burp Suite Browser
- Interception Tool: Burp Suite Community Edition
- Target URL: http://127.0.0.1:5000

## Rules
1. Perform all testing within the provided local lab.
2. Do not attack external websites or systems.
3. Use only the fictional credentials supplied with the lab.
4. Do not modify the application source code while attempting the challenge.

## Success Condition
The challenge is completed when you successfully access the Marvel Bank dashboard without completing OTP verification.

## Learning Outcome
After completing this challenge, learners should understand how improper enforcement of two-factor authentication can expose protected application resources.
