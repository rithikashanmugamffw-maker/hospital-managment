"""
AI-Powered Smart Hospital Management System
===========================================
Entry point: registers blueprints, initializes the DB, and runs the app.
"""
from flask import Flask
from config import Config
from models.db import init_db, close_db, get_db

# ── Blueprints ────────────────────────────────────────────────────────────────
from routes.auth    import auth_bp
from routes.admin   import admin_bp
from routes.patient import patient_bp
from routes.doctor  import doctor_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Teardown: close DB after each request
    app.teardown_appcontext(close_db)

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(patient_bp)
    app.register_blueprint(doctor_bp)

    # Context processor: inject session into all templates
    @app.context_processor
    def inject_session():
        from flask import session
        return dict(session=session)

    # Make get_db available in templates (for doctors list etc.)
    @app.context_processor
    def inject_doctors():
        try:
            db = get_db()
            doctors = db.execute("SELECT id, name FROM doctors").fetchall()
            patients = db.execute("SELECT id, name FROM patients").fetchall()
            return dict(all_doctors=doctors, all_patients=patients)
        except Exception:
            return dict(all_doctors=[], all_patients=[])

    return app


# ── Initialise & run ──────────────────────────────────────────────────────────
app = create_app()

if __name__ == '__main__':
    print("🏥  Initialising Hospital Management System...")
    init_db(app)
    print("🚀  Starting server at http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
