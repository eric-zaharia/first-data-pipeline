from airflow.www.app import create_app
from flask_appbuilder.security.sqla.models import User
from flask_appbuilder.security.sqla.manager import SecurityManager

app = create_app()
app.app_context().push()

sm: SecurityManager = app.appbuilder.sm

username = "admin"
password = "mysecurepassword"
role_name = "Admin"
email = "admin@example.com"
first_name = "Admin"
last_name = "User"

existing_user = sm.find_user(username=username)

if not existing_user:
    sm.add_user(
        username=username,
        first_name=first_name,
        last_name=last_name,
        email=email,
        role=sm.find_role(role_name),
        password=password,
    )
    print(f"✅ Created user '{username}'")
else:
    print(f"ℹ️ User '{username}' already exists")
