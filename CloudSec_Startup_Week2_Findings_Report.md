# Week 2 Cloud Security Configuration Audit
## CloudSec Startup — Findings Report

**Assessment type:** Static review of a synthetic AWS configuration export  
**Assessment focus:** Identity and Access Management (IAM), with supporting cloud-security controls  
**Scope:** `p171_aws_environment.json` and the supplied scope/rules document  
**Environment:** Fictional training environment; AWS account ID is a placeholder  
**Assessment date:** 24 December 2026  
**Status:** Completed from supplied evidence; no live cloud account was accessed

---

## 1. Executive summary

A static review of the supplied AWS configuration identified security weaknesses across all five checklist areas: IAM and access management, S3 storage, network security, compute/serverless/API security, and logging/monitoring.

The most significant issues are excessive privileges, publicly accessible customer exports, administrative and database ports exposed to the internet, an unauthenticated export API, and insufficient threat-detection coverage.

### Findings summary

| ID | Checklist area | Finding | Rating |
|---|---|---|---|
| IAM-01 | IAM | Root access key is present | High |
| IAM-02 | IAM | Deployment identity has AdministratorAccess, no MFA, and a 612-day-old access key | High |
| IAM-03 | IAM | Former contractor account remains enabled with PowerUserAccess and no MFA | High |
| IAM-04 | IAM | Lambda execution policy allows all actions on all resources | High |
| IAM-05 | IAM | Partner role trusts any principal (`*`) | High |
| IAM-06 | IAM | Password policy is weak and has no maximum age | Medium |
| STO-01 | S3 storage | Customer exports bucket is public-read and public-access block is disabled | High |
| STO-02 | S3 storage | Customer exports bucket has no encryption configured and no versioning | High |
| NET-01 | Network | SSH and RDP administrative access is open to `0.0.0.0/0` | High |
| NET-02 | Network | Database port 3306 is open to `0.0.0.0/0` | High |
| CMP-01 | Compute | Public EC2 instance does not require IMDSv2 | Medium |
| CMP-02 | Serverless | Database password is stored in Lambda environment configuration | Medium |
| API-01 | API security | `/export` endpoint has no authorization and no throttling | High |
| LOG-01 | Logging/monitoring | CloudTrail is not multi-region and log validation is disabled | Medium |
| LOG-02 | Logging/monitoring | CloudTrail retention is 30 days | Medium |
| LOG-03 | Logging/monitoring | GuardDuty is disabled | Medium |

**Overall assessment:** High risk. Multiple configuration entries indicate potentially direct exposure of sensitive data or privileged services. Prioritize IAM privilege reduction, private S3 access, restricted network rules, and API authorization.

> Ratings are qualitative assessments based on the supplied configuration evidence. They are not AWS Security Hub scores, CVSS scores, or proof that an incident occurred.

---

## 2. Scope, rules and methodology

The supplied scope document describes an AWS misconfiguration audit using a simulated environment export. It states that the data is synthetic and that testing must remain within an isolated lab or the provided files. No live account or third-party system was tested.

### Method

1. Reviewed the supplied AWS environment JSON.
2. Grouped the available settings into five cloud-security checklist areas.
3. Compared each setting with least-privilege, secure-default and defense-in-depth principles.
4. Recorded the exact configuration evidence available in the file.
5. Assigned High, Medium or Low ratings based on likely impact and exposure.
6. Added practical remediation recommendations.

### Evidence limitation

This is a **static configuration review**. The supplied JSON is the evidence source. No AWS API calls, live scans, packet captures, CloudTrail event review, or permission tests were performed. Findings describe the configuration represented in the export and should be revalidated in the actual cloud account before operational changes.

---

## 3. Checklist coverage

| Checklist area | Coverage | Result |
|---|---|---|
| 1. IAM and access management | Users, MFA, access keys, password policy, role permissions and trust policy | Findings identified |
| 2. S3 storage security | Public access, ACL, encryption and versioning | Findings identified |
| 3. Network security | Security-group inbound rules | Findings identified |
| 4. Compute, serverless and API security | EC2 metadata settings, Lambda environment configuration, API authorization and throttling | Findings identified |
| 5. Logging and monitoring | CloudTrail configuration, retention and GuardDuty | Findings identified |

All five checklist areas are covered using the fields available in the supplied environment export.

---

## 4. Detailed findings and evidence

### Area 1 — IAM and access management

#### IAM-01 — Root access key is present
**Rating: HIGH**

**Evidence:** `iam.root_access_key_present` is `true`.

**Risk:** Root credentials have broad account-level authority. A compromised root access key could allow extensive control over the account and its resources.

**Recommendation:**
- Remove the root access key after confirming it is not required for an approved recovery process.
- Do not use root credentials for routine administration.
- Protect root sign-in with MFA and tightly controlled recovery procedures.
- Monitor and alert on root account activity.

#### IAM-02 — Deployment identity has excessive privileges and weak credential controls
**Rating: HIGH**

**Evidence:** User `deploy-bot` has `AdministratorAccess`, MFA is `false`, and its access key age is 612 days.

**Risk:** A compromised deployment credential could provide broad control over cloud resources. The absence of MFA and the long-lived key increase credential risk.

**Recommendation:**
- Replace `AdministratorAccess` with a narrowly scoped deployment policy.
- Use a workload role or short-lived credentials instead of a long-lived user access key where possible.
- Rotate or revoke the old key through an approved change process.
- Require MFA for human users and apply appropriate workload identity controls to automation.
- Review the identity's activity and ownership.

#### IAM-03 — Former contractor identity retains access
**Rating: HIGH**

**Evidence:** User `ex-contractor` has `PowerUserAccess`, MFA is `false`, and `last_used_days` is 280.

**Risk:** An identity that may no longer have a business need retains substantial access. Dormant accounts can be overlooked and misused.

**Recommendation:**
- Confirm the account owner and current business need.
- If the engagement has ended, disable the identity and revoke its active credentials.
- Review access-key and session activity before closure.
- Add contractor expiry dates and periodic access recertification.

#### IAM-04 — Lambda execution role uses wildcard permissions
**Rating: HIGH**

**Evidence:** Role `lambda-exec` has policy values `Action: "*"` and `Resource: "*"`.

**Risk:** If the function or its credentials are compromised, wildcard permissions could allow actions across many services and resources.

**Recommendation:**
- Replace wildcard actions with only the API actions the function requires.
- Restrict resources to the specific resources used by the function.
- Separate roles for different workloads.
- Review permissions whenever the function changes.

#### IAM-05 — Partner role trusts any principal
**Rating: HIGH**

**Evidence:** Role `partner-access` has `trust_principal: "*"`.

**Risk:** A trust policy that accepts any principal may permit unintended external principals to assume the role, depending on the complete trust-policy conditions.

**Recommendation:**
- Restrict the trust relationship to the exact approved AWS account or principal.
- Add an external ID for third-party cross-account access where appropriate.
- Add conditions such as organization, source identity or other required context.
- Review and test the trust policy before deployment.

#### IAM-06 — Password policy is weak
**Rating: MEDIUM**

**Evidence:** Minimum password length is 6, symbols are not required, and `max_age_days` is 0.

**Risk:** The policy does not establish a strong minimum length or complexity expectation. The supplied export does not explain whether other compensating controls are applied.

**Recommendation:**
- Increase the minimum password length in line with the organization's authentication standard.
- Block commonly used or compromised passwords.
- Require MFA and use centralized identity controls where possible.
- Review password rotation policy in the context of current organizational standards; do not rely on periodic changes as a substitute for strong authentication and compromised-password detection.

---

### Area 2 — S3 storage security

#### STO-01 — Customer exports bucket is publicly readable
**Rating: HIGH**

**Evidence:** Bucket `demo-customer-exports` has `public_access_block: false` and ACL `public-read`.

**Risk:** Customer export objects may be accessible to unauthorised internet users. This could expose sensitive or personal data.

**Recommendation:**
- Remove public-read access.
- Enable all applicable S3 Block Public Access settings at bucket and account level.
- Use private access through approved IAM roles and policies.
- Review bucket policies, ACLs and access logs for unintended access.
- Confirm data classification and notify the responsible data owner if exposure is confirmed.

#### STO-02 — Customer exports bucket lacks encryption and versioning
**Rating: HIGH**

**Evidence:** Bucket `demo-customer-exports` has `encryption: null` and `versioning: false`.

**Risk:** Objects do not have encryption configured in the supplied export, and accidental deletion or overwrite may be harder to recover from.

**Recommendation:**
- Enable default server-side encryption, preferably using AWS KMS where required by the data classification.
- Enable versioning and define lifecycle/retention rules.
- Consider Object Lock where immutability is required and approved.
- Verify existing objects and backups against the organization's data-protection requirements.

**Positive evidence:** Bucket `demo-logs` is configured with public access blocked, a private ACL, KMS encryption and versioning enabled. Preserve these controls and verify that its bucket policy remains restrictive.

---

### Area 3 — Network security

#### NET-01 — Administrative ports are open to the internet
**Rating: HIGH**

**Evidence:** Security group `admin` permits inbound TCP 22 and TCP 3389 from `0.0.0.0/0`.

**Risk:** SSH and RDP services are reachable from any IPv4 source. This increases exposure to password attacks, exploitation attempts and unauthorized administrative access.

**Recommendation:**
- Remove unrestricted inbound rules.
- Permit administrative access only through an approved VPN, ZTNA gateway, bastion service or known management network.
- Prefer managed session access where supported.
- Require strong authentication and MFA for administrative access.
- Review flow logs and authentication logs for suspicious activity.

#### NET-02 — Database port is open to the internet
**Rating: HIGH**

**Evidence:** Security group `db` permits inbound TCP 3306 from `0.0.0.0/0`.

**Risk:** A database service may be directly reachable from the internet, increasing the likelihood of unauthorized connection attempts and data exposure.

**Recommendation:**
- Remove the public inbound rule.
- Allow database access only from the specific application security group or approved private subnet.
- Keep the database in private subnets where possible.
- Require encrypted database connections and strong database authentication.
- Monitor database connection activity.

**Positive evidence:** Security group `web` allows inbound TCP 443. This is consistent with HTTPS access, provided the associated application and other controls are configured securely.

---

### Area 4 — Compute, serverless and API security

#### CMP-01 — EC2 instance does not require IMDSv2
**Rating: MEDIUM**

**Evidence:** Instance `web-1` has `imds_v2_required: false` and `public_ip: true`.

**Risk:** The instance does not enforce the more robust IMDSv2 metadata access method. Depending on application and network conditions, metadata credentials may be at greater risk from certain request-forgery or local access paths.

**Recommendation:**
- Require IMDSv2.
- Review instance-role permissions and grant only the permissions the workload needs.
- Confirm that public exposure is necessary; place the instance behind an appropriately configured load balancer where suitable.
- Patch and monitor the instance.

#### CMP-02 — Database password is stored in Lambda environment configuration
**Rating: MEDIUM**

**Evidence:** Function `report-export` has an environment variable `DB_PASSWORD` with the example value `example-only`.

**Risk:** Environment configuration can expose secrets to principals or systems that can inspect function configuration or deployment artifacts. The supplied value is explicitly an example, so this review does not treat it as a confirmed real credential.

**Recommendation:**
- Do not store production secrets as plain environment values.
- Store secrets in AWS Secrets Manager or an approved secrets-management service.
- Grant the function permission to retrieve only its required secret.
- Rotate any real credential if it has been exposed.
- Keep secrets out of source control and logs.

#### API-01 — Export API has no authorization or throttling
**Rating: HIGH**

**Evidence:** API Gateway path `/export` has `authorization: NONE` and `throttling: false`.

**Risk:** The export endpoint appears to lack an authorization requirement and request-rate controls in the supplied configuration. If reachable, unauthorised users may be able to invoke the export operation, and the endpoint may be vulnerable to excessive requests.

**Recommendation:**
- Require an approved authentication and authorization mechanism, such as a validated authorizer or identity-provider integration.
- Enforce resource-level authorization so users can access only permitted exports.
- Configure throttling and usage controls.
- Validate inputs and log access decisions without recording secrets or sensitive data.
- Test access using approved test identities in the isolated lab.

---

### Area 5 — Logging and monitoring

#### LOG-01 — CloudTrail coverage and log validation are incomplete
**Rating: MEDIUM**

**Evidence:** CloudTrail is enabled, but `multi_region` is `false` and `log_validation` is `false`.

**Risk:** A single-region trail may not provide the intended account-wide visibility into activity in other regions. Without log validation, integrity verification is reduced.

**Recommendation:**
- Enable an organization-approved multi-region trail.
- Enable log-file validation.
- Deliver logs to a protected central logging bucket with restricted write/delete permissions.
- Alert on changes to trails, logging destinations and critical IAM settings.

#### LOG-02 — CloudTrail retention is 30 days
**Rating: MEDIUM**

**Evidence:** `cloudtrail.retention_days` is `30`.

**Risk:** Thirty days may be insufficient for investigations that begin after a longer delay or for organizational/compliance retention requirements.

**Recommendation:**
- Set retention based on legal, regulatory and incident-response requirements.
- Use lifecycle policies to transition or archive logs cost-effectively.
- Protect retained logs from unauthorized deletion or modification.

#### LOG-03 — GuardDuty is disabled
**Rating: MEDIUM**

**Evidence:** `guardduty.enabled` is `false`.

**Risk:** The account does not have GuardDuty enabled according to the supplied configuration. This removes a managed source of threat-detection findings for supported AWS data sources.

**Recommendation:**
- Enable GuardDuty in the required regions and accounts.
- Route findings to the security monitoring and incident-response process.
- Define alert ownership, severity handling and response playbooks.
- Periodically verify that detection services remain enabled.

---

## 5. Prioritized remediation plan

### Priority 1 — Immediate
1. Remove public-read access from `demo-customer-exports` and enable S3 Block Public Access.
2. Restrict database port 3306 to approved application sources only.
3. Restrict SSH/RDP access; remove `0.0.0.0/0` administrative rules.
4. Add authorization to `/export` and configure throttling.
5. Remove or disable the root access key through an approved account-owner change.
6. Replace wildcard IAM role permissions and restrict the partner trust relationship.

### Priority 2 — Near term
1. Review `deploy-bot` ownership, reduce its permissions, and replace/rotate its long-lived key.
2. Disable the former contractor identity if no longer required.
3. Enable encryption and versioning for the customer exports bucket.
4. Require IMDSv2 on `web-1`.
5. Move production secrets to an approved secrets manager.

### Priority 3 — Monitoring and governance
1. Enable multi-region CloudTrail and log validation.
2. Set log retention to the approved organizational period.
3. Enable GuardDuty and connect findings to incident response.
4. Establish periodic IAM access reviews and stale-account cleanup.
5. Reassess all five checklist areas after remediation.

---

## 6. Evidence register

The findings above are based on these exact fields in the supplied `p171_aws_environment.json`:

| Evidence source | Configuration values reviewed |
|---|---|
| `iam` | `root_access_key_present`; password policy; user MFA, policies and key age/last-used values; role policy and trust principal |
| `s3_buckets` | Public access block, ACL, encryption and versioning for each bucket |
| `security_groups` | Inbound ports and source CIDRs |
| `ec2` | IMDSv2 requirement and public IP |
| `lambda` | Environment configuration and execution role |
| `api_gateway` | Authorization and throttling |
| `cloudtrail` | Enabled state, multi-region setting, log validation and retention |
| `guardduty` | Enabled state |

The separate incident-log and Zero Trust roadmap files provide contextual examples of why identity lifecycle, MFA, least privilege, monitoring, data protection and segmentation matter. They are not treated as proof that the simulated AWS configuration experienced those incidents.

---

## 7. Conclusion

The supplied synthetic AWS configuration contains high-risk weaknesses in identity permissions, public storage exposure, network access and API protection. Logging and threat-detection controls also need improvement.

The assessment covers all five checklist areas and assigns each finding a High, Medium or Low rating. No Low-rated findings were identified from the available evidence; this does not mean that every unlisted control is secure. Controls not represented in the export remain unassessed.

**Acceptance check:** All 5 checklist areas covered; findings rated High/Medium/Low — **MET** for the supplied static configuration review.

**Next validation step:** After the cloud owner applies approved changes in the isolated training environment, export the updated configuration and repeat this review to confirm remediation.
