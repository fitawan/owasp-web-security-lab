# OWASP Juice Shop – Isolated Web Security Lab

**Internship:** EdVyro Ethical Hacking  
**Student:** Abdul Samad  
**Task:** 01 – Legal Scope and Isolated Lab  
**Date:** 18 December 2026

## 1. Project Overview

This project establishes a local web security testing environment using OWASP Juice Shop, Docker and Kali Linux.

The objective is to create a controlled practice environment and document authorized testing boundaries.

## 2. Technologies Used

- Kali Linux
- Oracle VirtualBox
- Docker Engine
- OWASP Juice Shop
- Python 3
- Mermaid

## 3. Lab Setup

OWASP Juice Shop was deployed inside a Docker container on Kali Linux.

Local application URL:

`http://127.0.0.1:3000`

Docker port binding:

`127.0.0.1:3000 -> 3000/tcp`

## 4. Project Structure

```text
task-1-lab-setup/
├── README.md
├── lab-topology.mmd
├── lab-topology.png
├── rules-of-engagement.md
├── lab-record.xlsx
├── create_lab_record.py
└── evidence/
    ├── listening-ports.txt
    └── isolation-check.txt
```

## 5. Verification

- Docker service successfully started.
- Juice Shop container successfully deployed.
- Application accessed through Kali Firefox.
- Docker port binding verified as 127.0.0.1:3000.
- VirtualBox network isolation remains pending separate verification.

## 6. Ethical Use

This lab is intended exclusively for authorized educational security testing.

Testing public websites, third-party systems or unauthorized targets is prohibited.

## 7. Limitations

This project currently verifies local Docker port binding. Complete VirtualBox network isolation has not yet been established.

## 8. AI Assistance

This project was developed with AI assistance for educational guidance, documentation and troubleshooting. All commands and configurations were reviewed and executed by the student.

## 9. License

MIT License.
