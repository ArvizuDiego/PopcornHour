from app import create_app
from app.models import db, User  

app = create_app()

with app.app_context():
    db.create_all()
    # crear usuario demo si no existe
    if not User.query.filter_by(email="moderator@example.com").first():
        u = User(username="moderator", email="moderator@example.com", role="moderator")
        u.set_password("Password123")
        db.session.add(u)
        db.session.commit()

if __name__ == "__main__":
    app.run(debug=True)
