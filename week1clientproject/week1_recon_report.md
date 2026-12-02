# Week 1 Reconnaissance Report — CloudSec Startup (Simulated Lab)

- **Date:** 2026-12-02
- **Operator / OS:** Kali Linux (`127.0.0.1` / `localhost`)
- **Authorized Scope:** Local machine / simulated lab environment only (no unauthorized external targets scanned or tested).

## 1. Environment & Tooling Check
- Working directory: `~/Documents/cynaris-internship-rithanyaa`
- Recon artifacts stored in: `week1clientproject/`
- Prior script present in repo: `dns_lookup.py`

## 2. Active Port & Service Scan Summary
- **Command:** `nmap -sT -F 127.0.0.1`
- **Target:** `localhost (127.0.0.1)`
- **Result:** Host is up (`0.00012s` latency); all 100 scanned common TCP ports reported `closed (conn-refused)` with no open network listeners detected during the scan.

## 3. Baseline Context & Next Steps (Week 2)
- Client context: Seed-stage Cloud/SaaS startup (12 employees, Bengaluru) establishing a baseline AWS misconfiguration audit covering S3 bucket ACLs/public access, IAM roles/trust, EC2 security groups, CloudTrail logging/retention, and IAM MFA enforcement[cite: 2, 3, 4].
- Reference packs reviewed (`cybersec_zero_trust_blueprint.txt`, `cybersec_enterprise_incident_logs.txt`, `cybersec_ad_hardening.txt`) to align audit checks with strong identity/MFA, least privilege, and logging practices[cite: 2, 3, 4].
- Next phase (Week 2): Vulnerability assessment across the five AWS checklist areas.
