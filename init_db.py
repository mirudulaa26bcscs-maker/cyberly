import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "cyberly.db")

CATEGORIES = [
    (
        1,
        "Cybersecurity Awareness",
        "🎓",
        "Educate users on online safety, cybercrime reporting, social media hygiene, and IoT risks."
    ),
    (
        2,
        "Threat Detection and Monitoring",
        "📡",
        "Detect phishing, malware, network anomalies, and security incidents in real time."
    ),
    (
        3,
        "Web and Application Security",
        "🔐",
        "Build strong authentication, encryption, file integrity, and cloud data protection systems."
    ),
    (
        4,
        "AI and Advanced Cybersecurity",
        "🤖",
        "Apply machine learning, AI assistants, and blockchain to modern defensive security."
    ),
]

PROJECTS = [
    # 1. Password Security Analyzer
    (
        "CYB-001", "Password Security Analyzer", 3,
        "Evaluates password strength in real time by checking length, entropy, character diversity, and common breach patterns.",
        "Help users create resilient passwords|Detect weak, reused, or predictable patterns|Educate beginners on entropy and brute-force resistance",
        "Covers client-side and server-side password strength scoring, pattern checks, and actionable improvement suggestions without storing raw passwords.",
        "Real-time strength meter|Entropy calculation|Dictionary & pattern checks|Actionable feedback tips|Zero password storage",
        "Python, Flask, JavaScript, HTML5, CSS3, Regex", "Beginner",
        "Users gain immediate insight into password weaknesses and learn to adopt strong, unique passphrases.", 1, 0
    ),
    # 2. Phishing Website Detection System
    (
        "CYB-002", "Phishing Website Detection System", 2,
        "Analyzes suspicious URLs and webpage characteristics to identify potential phishing websites before users enter credentials.",
        "Identify deceptive URLs and domains|Warn users against credential harvesting|Demonstrate heuristic and rule-based detection",
        "Inspects URL structure, domain age cues, suspicious keywords, HTTPS usage, and subdomain depth to classify URLs as safe, suspicious, or risky.",
        "URL heuristic scanner|Risk score breakdown|Suspicious keyword detection|HTTPS & domain checks|Scan history log",
        "Python, Flask, SQLite, JavaScript, BeautifulSoup", "Intermediate",
        "A functional URL analyzer that helps students recognize phishing indicators quickly and accurately.", 1, 0
    ),
    # 3. AI-Based Email Spam Detector
    (
        "CYB-003", "AI-Based Email Spam Detector", 4,
        "Uses natural language processing and machine learning to classify emails as legitimate or spam/phishing.",
        "Automate spam email filtering|Apply TF-IDF and classification models|Reduce exposure to social engineering",
        "Focuses on text preprocessing, feature extraction, and supervised classification using labeled spam datasets inside a web interface.",
        "Text preprocessing pipeline|Spam vs ham classification|Confidence score display|Keyword highlight view|Model accuracy summary",
        "Python, Scikit-learn, Flask, Pandas, NLTK", "Intermediate",
        "A working NLP classifier demonstrating how AI helps defend email inboxes from spam and phishing lures.", 1, 0
    ),
    # 4. Cybersecurity Awareness Portal
    (
        "CYB-004", "Cybersecurity Awareness Portal", 1,
        "Centralized educational hub teaching safe browsing, password hygiene, malware defense, and social engineering awareness.",
        "Promote everyday cyber hygiene|Explain common threats in plain language|Provide interactive quizzes for beginners",
        "Includes structured learning modules, visual threat guides, a terminology glossary, and self-assessment quizzes for students.",
        "Threat awareness guides|Interactive knowledge quiz|Terminology glossary|Best-practice checklists|Mobile-friendly layout",
        "HTML5, CSS3, JavaScript, Flask, SQLite", "Beginner",
        "An accessible awareness portal that measurably improves beginner understanding of cyber risks.", 1, 0
    ),
    # 5. Secure File Encryption System
    (
        "CYB-005", "Secure File Encryption System", 3,
        "Protects sensitive files using authenticated symmetric encryption so only authorized users with the key can read them.",
        "Protect confidential documents at rest|Demonstrate AES/Fernet encryption|Practice safe file handling without executing uploads",
        "Allows users to encrypt and decrypt local documents safely using strong cryptographic keys and validated file types.",
        "Fernet/AES encryption|Secure key generation|Safe file validation|Downloadable encrypted output|No server-side execution",
        "Python, Cryptography, Flask, HTML5, CSS3", "Intermediate",
        "A reliable file protection utility illustrating confidentiality principles and safe file handling.", 1, 0
    ),
    # 6. Two-Factor Authentication System
    (
        "CYB-006", "Two-Factor Authentication System", 3,
        "Enhances login security by requiring a time-based one-time password (TOTP) in addition to a hashed user password.",
        "Mitigate stolen-password attacks|Implement TOTP verification flow|Demonstrate secure session management",
        "Covers user registration, salted password hashing, QR code provisioning for authenticator apps, and one-time code validation.",
        "Password hashing with Werkzeug|TOTP QR code setup|6-digit OTP verification|Backup recovery codes|Secure session cookies",
        "Python, Flask, PyOTP, QRCode, SQLite", "Intermediate",
        "A complete multi-factor login prototype mirroring industry-standard account protection.", 0, 0
    ),
    # 7. Network Security Monitoring Dashboard
    (
        "CYB-007", "Network Security Monitoring Dashboard", 2,
        "Visualizes network traffic patterns, active connections, and unusual activity spikes from a single command dashboard.",
        "Monitor simulated/local traffic logs|Highlight anomalous connection spikes|Present alerts in a clear SOC-style UI",
        "Ingests structured network log samples, summarizes protocol distribution, and displays severity-based alert feeds.",
        "Live-style alert feed|Traffic summary charts|Severity filtering|IP activity table|Exportable incident report",
        "Python, Flask, SQLite, JavaScript, Chart.js", "Intermediate",
        "A SOC-inspired monitoring dashboard helping learners interpret network telemetry and anomalies.", 1, 0
    ),
    # 8. Cybercrime Reporting Management System
    (
        "CYB-008", "Cybercrime Reporting Management System", 1,
        "Streamlined web platform enabling users to submit, categorize, and track cybercrime incident reports securely.",
        "Simplify incident reporting for victims|Standardize evidence descriptions|Track report resolution status",
        "Provides validated submission forms, unique tracking IDs, status updates, and an admin overview panel with safe data handling.",
        "Validated incident form|Unique ticket ID tracking|Category classification|Status workflow updates|Safe attachment metadata",
        "Python, Flask, SQLite, HTML5, CSS3, JavaScript", "Beginner",
        "A structured reporting workflow demonstrating responsible cyber incident documentation.", 0, 0
    ),
    # 9. Malware Awareness and Detection System
    (
        "CYB-009", "Malware Awareness and Detection System", 2,
        "Educates users on malware families (ransomware, trojans, spyware) and performs safe hash-based file signature checks.",
        "Differentiate major malware types|Demonstrate SHA-256 signature matching|Encourage safe download habits",
        "Uses cryptographic hash comparison against a sample signature list—never executing uploaded files—plus an interactive malware encyclopedia.",
        "Malware encyclopedia|SHA-256 hash scanner|Signature lookup table|Prevention checklists|Safe static inspection",
        "Python, Hashlib, Flask, SQLite, JavaScript", "Intermediate",
        "Users understand how signature-based detection works and learn to avoid common infection vectors.", 0, 0
    ),
    # 10. Digital Footprint Analyzer
    (
        "CYB-010", "Digital Footprint Analyzer", 1,
        "Helps users assess what personal information they expose online and offers privacy-hardening recommendations.",
        "Raise awareness of online exposure|Audit privacy settings across platforms|Provide prioritized cleanup steps",
        "Guides users through an interactive privacy checklist covering social media, email, browser cookies, and data brokers.",
        "Privacy exposure quiz|Risk score calculator|Platform hardening tips|Actionable checklist|Progress summary",
        "HTML5, CSS3, JavaScript, Flask, SQLite", "Beginner",
        "A practical self-audit tool helping individuals shrink their attack surface and protect privacy.", 0, 0
    ),
    # 11. Secure Login Management System
    (
        "CYB-011", "Secure Login Management System", 3,
        "Implements best-practice authentication with salted password hashing, parameterized SQL queries, and lockout protection.",
        "Prevent SQL injection and weak storage|Enforce input validation rules|Demonstrate secure session lifecycle",
        "Builds registration, login, logout, and profile management workflows using OWASP-aligned authentication controls.",
        "Salted password hashing|Parameterized SQL queries|Brute-force rate limiting|Input validation messages|Protected routes",
        "Python, Flask, Werkzeug, SQLite, HTML5", "Beginner",
        "A reusable secure authentication blueprint students can integrate into any Flask web app.", 0, 0
    ),
    # 12. File Integrity Verification System
    (
        "CYB-012", "File Integrity Verification System", 3,
        "Generates and verifies SHA-256 cryptographic checksums to detect unauthorized tampering or corruption of files.",
        "Verify file authenticity and integrity|Detect bit-level modifications instantly|Log integrity check results",
        "Supports computing baseline hashes for important files and comparing future uploads against stored baselines.",
        "SHA-256 checksum generator|Baseline hash storage|Tamper detection alert|Comparison history log|Safe read-only handling",
        "Python, Hashlib, Flask, SQLite, JavaScript", "Beginner",
        "A dependable integrity checker illustrating how hashing protects critical software and records.", 0, 0
    ),
    # 13. AI-Based Fake Website Awareness Tool
    (
        "CYB-013", "AI-Based Fake Website Awareness Tool", 4,
        "Combines AI-driven content cues with visual awareness tips to help users spot fake e-commerce and banking clones.",
        "Expose clone-site deception tactics|Explain domain spoofing visually|Empower safe online shopping",
        "Scores text and URL indicators commonly found on fraudulent storefronts and teaches users how to verify legitimacy.",
        "Clone-risk indicator check|Visual red-flag guide|Domain typo detection|Safe shopping checklist|Educational explanations",
        "Python, Flask, Scikit-learn, JavaScript, HTML5", "Intermediate",
        "An engaging awareness tool reducing the likelihood of falling for fake online stores.", 0, 0
    ),
    # 14. Cyber Risk Assessment Tool
    (
        "CYB-014", "Cyber Risk Assessment Tool", 1,
        "Guided questionnaire that calculates an organization's or student's cyber risk posture across key security controls.",
        "Quantify common security gaps|Prioritize remediation by risk level|Introduce risk management concepts",
        "Evaluates access control, backups, patching, awareness, and incident response readiness to generate a tailored risk report.",
        "Weighted risk scoring|Category breakdown view|High/Medium/Low rating|Prioritized recommendations|Printable summary",
        "Python, Flask, SQLite, JavaScript, CSS3", "Beginner",
        "A clear risk report helping beginners understand structured security assessments.", 0, 0
    ),
    # 15. Social Media Account Security Advisor
    (
        "CYB-015", "Social Media Account Security Advisor", 1,
        "Interactive advisor that recommends privacy settings, phishing defenses, and recovery setups for major social platforms.",
        "Reduce account takeover risks|Guide users through privacy settings|Explain impersonation and scam tactics",
        "Covers account locking, 2FA, login alerts, third-party app revocation, and safe sharing habits across popular platforms.",
        "Platform-specific guides|Security score tracker|Impersonation tips|Recovery checklist|Beginner-friendly UI",
        "HTML5, CSS3, JavaScript, Flask", "Beginner",
        "Users leave with stronger, properly configured social media accounts resistant to hijacking.", 0, 0
    ),
    # 16. Security Incident Alert System
    (
        "CYB-016", "Security Incident Alert System", 2,
        "Centralized alerting module that logs security events, classifies severity, and notifies responders quickly.",
        "Organize incident alerts by severity|Reduce response time during threats|Maintain an auditable event log",
        "Supports creating, triaging, filtering, and resolving security alerts with timestamps and category tags.",
        "Severity classification|Real-time alert dashboard|Filter by status/type|Incident notes log|Resolution tracking",
        "Python, Flask, SQLite, JavaScript, CSS3", "Intermediate",
        "A practical incident triage board modeling core security operations workflows.", 0, 0
    ),
    # 17. Cloud Data Security Management System
    (
        "CYB-017", "Cloud Data Security Management System", 3,
        "Demonstrates access control, encryption metadata, and audit logging for protecting data stored in cloud environments.",
        "Illustrate least-privilege access|Track who accesses sensitive files|Highlight cloud misconfiguration risks",
        "Models role-based permissions, encrypted asset records, sharing rules, and access audit trails inside a unified console.",
        "Role-based access control|Asset classification tags|Access audit log|Sharing risk warnings|Compliance checklist",
        "Python, Flask, SQLite, Cryptography, JavaScript", "Advanced",
        "A clear blueprint of cloud security governance and least-privilege data management.", 0, 1
    ),
    # 18. IoT Device Security Awareness System
    (
        "CYB-018", "IoT Device Security Awareness System", 1,
        "Educates homeowners and students on securing smart cameras, routers, and wearables against default-credential attacks.",
        "Explain IoT threat landscapes|Promote network segmentation habits|Provide device hardening checklists",
        "Features an interactive smart-home security guide covering firmware updates, default passwords, and guest Wi-Fi isolation.",
        "Smart-home risk guide|Firmware update tips|Default-password warnings|Network segmentation map|Interactive checklist",
        "HTML5, CSS3, JavaScript, Flask, SQLite", "Beginner",
        "Learners understand how to protect everyday connected devices from botnets and hijacking.", 0, 1
    ),
    # 19. Blockchain-Based Document Verification System
    (
        "CYB-019", "Blockchain-Based Document Verification System", 4,
        "Stores cryptographic document hashes in an immutable hash-chained ledger to verify certificates and records without tampering.",
        "Prevent document forgery|Demonstrate hash-chain immutability|Enable instant authenticity checks",
        "Simulates a lightweight tamper-evident ledger in SQLite linking each document's SHA-256 hash to the previous block's hash.",
        "Hash-chained ledger|Certificate registration|Instant tamper check|Chain integrity verifier|Block explorer view",
        "Python, Hashlib, Flask, SQLite, JavaScript", "Advanced",
        "A tangible demonstration of how blockchain concepts guarantee verifiable, tamper-evident records.", 0, 1
    ),
    # 20. AI Cybersecurity Assistant
    (
        "CYB-020", "AI Cybersecurity Assistant", 4,
        "Interactive Q&A assistant that answers beginner cybersecurity questions, explains attack terms, and suggests defensive tips.",
        "Make cybersecurity learning conversational|Provide instant safety guidance|Recommend relevant projects and guides",
        "Matches user queries against a curated knowledge base of threats, definitions, best practices, and CYBERLY project recommendations.",
        "Instant threat explanations|Safety tip recommendations|Project discovery helper|Guided prompt buttons|Beginner-friendly tone",
        "Python, Flask, JavaScript, NLP, SQLite", "Advanced",
        "An intelligent learning companion that lowers the barrier to entering cybersecurity.", 0, 1
    ),
]

LEARNING_RESOURCES = [
    ("Cybersecurity Basics", "CIA Triad Explained", "Beginner",
     "Confidentiality keeps data private, Integrity ensures data is unaltered, and Availability guarantees authorized users can access systems when needed."),
    ("Cybersecurity Basics", "Principle of Least Privilege", "Beginner",
     "Grant users and applications only the minimum permissions required to perform their tasks, reducing the impact of compromised accounts."),
    ("Online Safety Guidelines", "Strong Passwords & MFA", "Beginner",
     "Use unique passphrases of 12+ characters for every service, store them in a trusted password manager, and enable Two-Factor Authentication everywhere."),
    ("Online Safety Guidelines", "Public Wi-Fi Safety", "Beginner",
     "Avoid banking or entering sensitive credentials on open public Wi-Fi networks. Prefer mobile data or a reputable VPN when traveling."),
    ("Common Cyberattack Explanations", "Phishing Attacks", "Beginner",
     "Attackers impersonate banks, employers, or services via email/SMS to steal passwords or OTPs. Always check sender domains and avoid urgent links."),
    ("Common Cyberattack Explanations", "Malware & Ransomware", "Intermediate",
     "Malicious software harms devices or encrypts files for ransom. Download software only from official sources and keep regular offline backups."),
    ("Cybersecurity Terminology", "Encryption vs Hashing", "Intermediate",
     "Encryption is reversible with a key to protect confidentiality. Hashing is one-way (e.g., SHA-256) and used to verify integrity or store passwords safely."),
    ("Cybersecurity Terminology", "Zero-Day Vulnerability", "Advanced",
     "A software flaw unknown to the vendor before attackers exploit it. Defense relies on timely patching, monitoring, and defense-in-depth."),
]


def init_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            icon TEXT NOT NULL,
            description TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_code TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            category_id INTEGER NOT NULL,
            description TEXT NOT NULL,
            objectives TEXT NOT NULL,
            scope TEXT NOT NULL,
            features TEXT NOT NULL,
            technologies TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            expected_outcome TEXT NOT NULL,
            is_featured INTEGER DEFAULT 0,
            is_recent INTEGER DEFAULT 0,
            FOREIGN KEY (category_id) REFERENCES categories (id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS learning_resources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            section TEXT NOT NULL,
            title TEXT NOT NULL,
            level TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.executemany(
        "INSERT OR IGNORE INTO categories (id, name, icon, description) VALUES (?, ?, ?, ?)",
        CATEGORIES,
    )

    cursor.execute("SELECT COUNT(*) FROM projects")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("""
            INSERT INTO projects (
                project_code, title, category_id, description, objectives,
                scope, features, technologies, difficulty, expected_outcome,
                is_featured, is_recent
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, PROJECTS)

    cursor.execute("SELECT COUNT(*) FROM learning_resources")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO learning_resources (section, title, level, content) VALUES (?, ?, ?, ?)",
            LEARNING_RESOURCES,
        )

    conn.commit()
    conn.close()
    print(f"Database initialized at {DB_PATH}")


if __name__ == "__main__":
    init_database()
