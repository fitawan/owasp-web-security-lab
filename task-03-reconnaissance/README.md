# Local Reconnaissance and Attack Surface Map

## Project Overview

This project documents an authorized reconnaissance assessment of a locally hosted OWASP Juice Shop application.

The objective was to identify network services, inspect web application routes and HTTP behaviour, collect evidence, and develop preliminary security risk hypotheses.

## Lab Environment

| Component | Details |
|---|---|
| Operating System | Kali Linux |
| Target Application | OWASP Juice Shop |
| Deployment | Docker |
| Container IP | 172.17.0.2 |
| Local URL | http://127.0.0.1:3000 |
| Assessment Scope | Local authorized lab |

## Tools Used

- **Nmap:** TCP port and service discovery.
- **WhatWeb:** Web technology fingerprinting.
- **Nikto:** Automated web server observations.
- **Burp Suite Community:** HTTP request and response inspection.
- **curl:** HTTP header inspection.

## Key Findings

1. The target was reachable within the local lab.
2. TCP port 3000 was identified as open.
3. The application was identified as OWASP Juice Shop.
4. The search API endpoint `/rest/products/search` was observed.
5. HTTP response headers and static product resources were inspected.
6. Preliminary security risk hypotheses were documented.

No vulnerability was confirmed during this reconnaissance phase.

## Repository Structure

```text
task-03-reconnaissance/
├── evidence/
│   ├── http-headers.txt
│   ├── nmap-full-port-scan.txt
│   └── service-inventory.txt
├── reports/
│   ├── service-inventory.md
│   └── risk-hypotheses.md
├── diagrams/
│   ├── attack-surface-map.mmd
│   └── attack-surface-map.png
└── README.md
```

## How to Review

1. Review the Nmap scan evidence.
2. Read the service inventory.
3. Review the preliminary risk hypotheses.
4. Open the attack-surface diagram.
5. Examine the HTTP header observations.

## Limitations

- The assessment was limited to the local training application.
- Some automated scanner results require further verification.
- The populated search query value was not confirmed in the captured Burp request.
- Risk hypotheses are not confirmed vulnerabilities.
- This project does not represent a complete penetration test.

## Ethical Use Disclaimer

This project was conducted for educational purposes against an authorized local training environment.

Do not scan or test systems without explicit permission.

## AI Assistance

AI assistance was used for learning, documentation guidance, and report organization. Technical observations were based on the collected lab evidence.

## License

This project is licensed under the MIT License.
