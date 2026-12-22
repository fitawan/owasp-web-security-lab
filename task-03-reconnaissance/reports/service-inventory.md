# Service Inventory — OWASP Juice Shop

## 1. Assessment Overview

| Field | Details |
|---|---|
| Project | Local Reconnaissance and Attack Surface Map |
| Target Application | OWASP Juice Shop |
| Target IP | 172.17.0.2 |
| Local Access URL | http://127.0.0.1:3000 |
| Assessment Type | Authorized Local Lab Reconnaissance |
| Status | Reconnaissance in progress |

## 2. Network Service Discovery

**Tool:** Nmap

| Field | Finding |
|---|---|
| Target | 172.17.0.2 |
| Host Status | Up |
| Open TCP Port | 3000 |
| Service Identification | HTTP-based web application |
| Other TCP Ports | 65,534 closed |
| Evidence | nmap full port scan |

Note: Nmap displayed the service label `ppp`, but this identification was not confirmed. HTTP behaviour was observed during service inspection.

## 3. Web Technology Fingerprinting

**Tool:** WhatWeb

Observed information:

- HTTP status: 200 OK
- Application title: OWASP Juice Shop
- HTML5 detected
- JavaScript module scripts detected
- X-Frame-Options: SAMEORIGIN
- Uncommon HTTP headers observed.

## 4. HTTP Header Observations

**Tools:** curl and Burp Suite

| Header | Observed Value |
|---|---|
| Access-Control-Allow-Origin | * |
| X-Content-Type-Options | nosniff |
| X-Frame-Options | SAMEORIGIN |
| Permissions-Policy | payment=(self) |
| X-Recruiting | /#/jobs |

## 5. Application Interface and API Observations

**Tool:** Burp Suite Community Edition

| Component | Observation |
|---|---|
| Search API | /rest/products/search |
| HTTP Method | GET |
| Query Parameter | q |
| Captured Query Value | Empty in inspected request |
| Product Image Resources | /assets/public/images/products/ |
| Response Status | 304 in inspected request |

Note: The captured request did not establish the actual search-term transmission. Further verification is required.

## 6. Preliminary Assessment Notes

- One open TCP port was identified.
- The target hosts the OWASP Juice Shop web application.
- A search API endpoint was observed.
- HTTP response headers were collected.
- Product image resources were observed.
- Nikto reported potential backup-file paths and a missing-header warning. These observations remain unverified.
- No confirmed vulnerability is established by this reconnaissance inventory.

## 7. Evidence References

Supporting evidence is maintained in the `evidence/` directory.

- Nmap service scan
- Nmap full TCP port scan
- WhatWeb output
- HTTP response headers
- Burp Suite request and response observations

## 8. Assessment Scope

All observations relate to the locally owned OWASP Juice Shop training application. No public targets were included in this assessment.

**Assessment status:** Reconnaissance evidence collected; final attack-surface mapping and risk-hypothesis documentation pending.
