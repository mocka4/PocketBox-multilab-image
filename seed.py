from app import app
from extensions import db
from models import Lab, Flag

with app.app_context():

    labs_data = [
        {
            "name": "Command Injection 101",
            "slug": "cmd-injection-101",
            "description": "Exploit a ping tool vulnerable to command injection.",
            "difficulty": "Medium",
            "points": 20,
            "zip_filename": "cmd_injection_101.zip",
            "flag": "POCKET{command_injection_master}"
        },
        {
            "name": "File Upload Bypass",
            "slug": "file-upload-bypass",
            "description": "Bypass weak file upload restrictions to get the flag.",
            "difficulty": "Medium",
            "points": 20,
            "zip_filename": "file_upload_bypass.zip",
            "flag": "POCKET{upload_bypass_pro}"
        }
    ]

    for data in labs_data:
        if not Lab.query.filter_by(slug=data["slug"]).first():
            lab = Lab(
                name=data["name"],
                slug=data["slug"],
                description=data["description"],
                difficulty=data["difficulty"],
                points=data["points"],
                zip_filename=data["zip_filename"]
            )
            db.session.add(lab)
            db.session.commit()

            flag = Flag(lab_id=lab.id, flag_value=data["flag"])
            db.session.add(flag)
            db.session.commit()

            print(f"{data['name']} added.")