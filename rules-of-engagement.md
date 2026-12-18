# Rules of Engagement (RoE)
## OWASP Juice Shop – Isolated Web Security Lab

**Project:** EdVyro Ethical Hacking Internship  
**Student:** Abdul Samad  
**Target:** OWASP Juice Shop  
**Target Address:** http://127.0.0.1:3000  
**Environment:** Kali Linux, VirtualBox, Docker  
**Date:** 18 December 2026

### 1. Purpose
The purpose of this lab is to practice ethical web security testing in a controlled, educational environment.

### 2. Authorized Scope
Testing is strictly limited to the locally running OWASP Juice Shop application controlled by the student.

### 3. Allowed Activities
- Application configuration review.
- Local service identification.
- Authentication and access-control assessment.
- Security header review.
- Input validation assessment.
- Documentation of security observations.
- Defensive remediation recommendations.

### 4. Prohibited Activities
- Testing public websites or third-party systems.
- Accessing systems without written permission.
- Attacking external IP addresses.
- Denial-of-service testing.
- Destructive testing or data deletion.
- Testing outside the defined lab scope.

### 5. Isolation Requirements
The Juice Shop application is published on 127.0.0.1:3000 only. Docker port binding has been verified. VirtualBox network isolation must be separately assessed before claiming complete network isolation.

### 6. Stop Conditions
Testing must stop immediately if:
- The target becomes accessible outside the authorized scope.
- Unexpected external systems are involved.
- Sensitive information is exposed.
- The lab behaves unexpectedly or becomes unstable.

### 7. Evidence Handling
All screenshots, logs and findings will be stored in the project repository. Passwords and sensitive personal information will not be included.

### 8. Authorization and Sign-off

I, Abdul Samad, confirm that I will only perform security testing against systems I own or have explicit permission to test.

**Student Name:** Abdul Samad

**Signature:** ____________________

**Date:** 18 December 2026

**Version:** 1.0
