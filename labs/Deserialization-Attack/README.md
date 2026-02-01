🧪 Lab: Insecure Deserialization — Session Trust Abuse

🎯 Objective:
Escalate your privileges to admin and capture the flag.

🧠 Description:
The app stores user session data inside a cookie.
This data is encoded but not protected.

🔥 Vulnerability:
The server blindly trusts client-side serialized data.
If you tamper with the cookie, you may change your role.

🏁 Flag Location:
The flag appears on the dashboard when your role is "admin".