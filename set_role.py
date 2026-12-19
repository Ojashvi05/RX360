"""Assign a role (patient | doctor | admin) to a Firebase user.
Usage: python set_role.py user@example.com doctor
The user must sign out/in (or refresh their token) afterwards."""
import sys
from firebase_admin import auth
import firebase_client

if len(sys.argv) != 3 or sys.argv[2] not in {"patient", "doctor", "admin"}:
    sys.exit(__doc__)
firebase_client.get_db()
user = auth.get_user_by_email(sys.argv[1])
auth.set_custom_user_claims(user.uid, {"role": sys.argv[2]})
print(f"{sys.argv[1]} ({user.uid}) is now {sys.argv[2]}")
