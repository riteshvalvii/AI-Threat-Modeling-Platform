def analyze_threats(description):

    description = description.lower()

    threats = []

    # Login / Authentication
    if "login" in description or "authentication" in description:
        threats.append({
           
    "threat": "Broken Authentication",
    "stride": "Spoofing",
    "owasp": "Identification and Authentication Failures",
    "risk": "High",
    "mitigation": "Use Multi-Factor Authentication (MFA) and secure password policies."

        })

    # Database
    if "database" in description or "mysql" in description or "sql" in description:
        threats.append({
            "threat": "SQL Injection",
            "stride": "Tampering",
            "owasp": "Injection",
            "risk": "High",
            "mitigation": "Use parameterized queries and input validation."
        })

    # Payment
    if "payment" in description:
        threats.append({
            "threat": "Sensitive Data Exposure",
            "stride": "Information Disclosure",
            "owasp": "Cryptographic Failures",
            "risk": "High",
            "mitigation": "Encrypt payment and customer data."
        })

    # Admin
    if "admin" in description:
        threats.append({
            "threat": "Privilege Escalation",
            "stride": "Elevation of Privilege",
            "owasp": "Broken Access Control",
            "risk": "Medium",
            "mitigation": "Implement role-based access control."
        })

    # API
    if "api" in description:
        threats.append({
            "threat": "API Abuse",
            "stride": "Denial of Service",
            "owasp": "Security Misconfiguration",
            "risk": "Medium",
            "mitigation": "Secure APIs with authentication and rate limiting."
        })

    if not threats:
        threats.append({
            "threat": "No major threats detected",
            "stride": "None",
            "owasp": "None",
            "risk": "Low",
            "mitigation": "Continue following secure coding practices."
        })

    # Calculate summary
    high = 0
    medium = 0
    low = 0

    for threat in threats:
        if threat["risk"] == "High":
            high += 1
        elif threat["risk"] == "Medium":
            medium += 1
        else:
            low += 1

    total = len(threats)

    score = max(0, 100 - (high * 25 + medium * 10 + low * 2))

    return {
        "threats": threats,
        "summary": {
            "total": total,
            "high": high,
            "medium": medium,
            "low": low,
            "score": score
        }
    }