# Risk Hypotheses — OWASP Juice Shop

## 1. Assessment Overview

| Field | Details |
|---|---|
| Target | OWASP Juice Shop |
| Target IP | 172.17.0.2 |
| Application URL | http://127.0.0.1:3000 |
| Assessment Type | Authorized Local Lab Reconnaissance |
| Assessment Stage | Preliminary Risk Assessment |

## 2. Identified Observations and Risk Hypotheses

### RISK-01: Cross-Origin Resource Sharing (CORS)

**Observation:**
The HTTP response included:

`Access-Control-Allow-Origin: *`

**Potential Risk:**
A wildcard origin policy may allow cross-origin access to resources. Its actual security impact depends on the resources, authentication requirements and browser behaviour.

**Verification Status:** Not confirmed as a vulnerability.

### RISK-02: Search API Input Handling

**Observation:**
The following endpoint was observed:

`GET /rest/products/search?q=`

**Potential Risk:**
Search input handling and server-side validation should be assessed.

**Verification Status:** Not confirmed.

**Limitation:** The captured request contained an empty query value. Transmission of a populated search value was not established.

### RISK-03: Potentially Exposed Resources

**Observation:**
Nikto reported an entry for `/ftp/` in `robots.txt`.

**Potential Risk:**
The referenced directory may expose resources that should not be publicly accessible.

**Verification Status:** Requires manual verification.

### RISK-04: Cookie Security Configuration

**Observation:**
The captured request included cookies named `language` and `welcomebanner_status`.

**Potential Risk:**
Cookie security attributes and session-management behaviour should be reviewed where applicable.

**Verification Status:** Not assessed.

### RISK-05: Security Header Consistency

**Observation:**
Nikto reported that `X-Content-Type-Options` was missing. However, a later Burp response showed:

`X-Content-Type-Options: nosniff`

**Potential Risk:**
Different response paths or conditions may have inconsistent security headers.

**Verification Status:** Inconsistent observation; further verification required.

### RISK-06: Potential Backup Files

**Observation:**
Nikto reported multiple potentially interesting backup-file paths.

**Potential Risk:**
If genuine backup files are publicly accessible, they could expose application information.

**Verification Status:** Unverified. Scanner output alone does not confirm file existence.

## 3. Risk Assessment Summary

| ID | Area | Current Status |
|---|---|---|
| RISK-01 | CORS policy | Review required |
| RISK-02 | Search input handling | Review required |
| RISK-03 | Resource exposure | Unverified |
| RISK-04 | Cookie configuration | Not assessed |
| RISK-05 | Security headers | Inconsistent observation |
| RISK-06 | Backup-file exposure | Unverified |

## 4. Conclusion

The reconnaissance phase identified the application's network service, HTTP interface, search API endpoint, response headers and potentially interesting resource paths.

These observations provide starting points for further security assessment. No confirmed vulnerability is claimed in this preliminary report.

All testing was limited to the locally owned OWASP Juice Shop training environment.

**Assessment Status:** Preliminary risk hypotheses documented.
