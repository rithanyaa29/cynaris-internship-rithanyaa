Week 1 Project: DVWA – OWASP Top 10 Audit Lab Setup

1. Project Overview

Deployed Damn Vulnerable Web Application (DVWA) locally using Docker to establish a controlled environment for web application security learning.

2. Lab Environment

Operating System: Kali Linux

Container Platform: Docker

Docker Image: vulnerables/web-dvwa

Container Name: dvwa-lab

Target URL: http://127.0.0.1/dvwa/

Host Port: 80

Port Binding: 127.0.0.1:80

3. Deployment and Access

The existing DVWA Docker image was used to create a local container. The application was accessed through the browser using the localhost address.

4. HTTP and HTTPS Verification

HTTP: Successful – HTTP 200 OK.

HTTPS: Connection failed – HTTPS is not configured on the current container endpoint.

5. DVWA Security Configuration

Initial security level: Low.

The Low security level was selected for initial lab testing.

6. Lab Isolation

Docker port publishing was restricted to 127.0.0.1 to prevent direct access through the host's external network interfaces.

7. Deliverable

lab_setup_screenshot.png

8. Conclusion

Successfully deployed DVWA locally using Docker, verified HTTP accessibility, checked HTTPS availability, configured the initial security level, and restricted the published port to localhost.
9. Verification Evidence

- Docker container status: Running.
- Localhost port binding: Confirmed.
- HTTP response: 200 OK.
- HTTPS response: Connection failed.
- DVWA security level: Low.
