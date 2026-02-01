from app import app
from extensions import db
from models import Lab, Flag

labs = [
    {
        "name": "Command Injection Starter",
        "slug": "cmdi-starter",
        "description": "Exploit unsafe system command execution.",
        "difficulty": "Easy",
        "points": 10,
        "zip_filename": "cmdi_lab.zip",
        "flag": "flag{cmd_injection_success}"
    },
    {
        "name": "Broken Authentication",
        "slug": "broken-auth",
        "description": "Exploit weak session handling to access admin.",
        "difficulty": "Medium",
        "points": 20,
        "zip_filename": "broken_auth_lab.zip",
        "flag": "flag{session_hijacked}"
    },
    {
        "name": "IDOR Vulnerability",
        "slug": "idor-lab",
        "description": "Access data by modifying object IDs.",
        "difficulty": "Medium",
        "points": 20,
        "zip_filename": "idor_lab.zip",
        "flag": "flag{idor_exploited}"
    },
    {
        "name": "File Upload Bypass",
        "slug": "file-upload-bypass",
        "description": "Upload a malicious file to gain server access.",
        "difficulty": "Medium",
        "points": 25,
        "zip_filename": "upload_lab.zip",
        "flag": "flag{upload_shell_access}"
    },
    {
        "name": "SSRF Exploitation",
        "slug": "ssrf-lab",
        "description": "Exploit server-side request forgery to access internal services.",
        "difficulty": "Hard",
        "points": 30,
        "zip_filename": "ssrf_lab.zip",
        "flag": "flag{ssrf_internal_access}"
    },
    {
        "name": "Deserialization Attack",
        "slug": "deserialization-lab",
        "description": "Exploit insecure deserialization for code execution.",
        "difficulty": "Hard",
        "points": 35,
        "zip_filename": "deserialization_lab.zip",
        "flag": "flag{object_injection_rce}"
    },
    {
        "name": "Race Condition Exploit",
        "slug": "race-condition",
        "description": "Exploit a race condition to duplicate rewards.",
        "difficulty": "Hard",
        "points": 40,
        "zip_filename": "race_lab.zip",
        "flag": "flag{race_condition_win}"
    }
]

with app.app_context():
    for lab_data in labs:
        existing = Lab.query.filter_by(slug=lab_data["slug"]).first()
        if not existing:
            lab = Lab(
                name=lab_data["name"],
                slug=lab_data["slug"],
                description=lab_data["description"],
                difficulty=lab_data["difficulty"],
                points=lab_data["points"],
                zip_filename=lab_data["zip_filename"]
            )
            db.session.add(lab)
            db.session.commit()

            flag = Flag(lab_id=lab.id, flag_value=lab_data["flag"])
            db.session.add(flag)
            db.session.commit()

    print("✅ Labs seeded successfully!")
