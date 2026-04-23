from flask import Flask, render_template, redirect, session, url_for, request, flash
from datetime import datetime, timedelta, date
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = "dev-secret-key"

db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(200), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    JobApplication = db.relationship("JobApplication", backref="user", lazy=True, cascade="all, delete-orphan")

class JobApplication(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    company = db.Column(db.String(200),nullable=False)
    role_title = db.Column(db.String(200), nullable=False)
    status = db.Column(db.String(50), nullable=False, default="Saved")
    date_applied = db.Column(db.Date, nullable=True)
    follow_up_date = db.Column(db.Date, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    link = db.Column(db.Text, nullable=True)
    archived = db.Column(db.Boolean, default=False, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        existing_username = User.query.filter_by(username=request.form["username"]).first()
        existing_email = User.query.filter_by(email=request.form["email"]).first()
        if existing_email or existing_username:
            flash("username or email already exists")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(request.form["password"])

        user = User(
            username=request.form["username"],
            email=request.form["email"],
            password=hashed_password
        )

        db.session.add(user)
        db.session.commit()
        return redirect("/")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):
            session["username"] = user.username
            session["user_id"] = user.id
            return redirect("/")

        flash("Invalid email or password")
        return redirect(url_for("login"))

    return render_template("login.html")



@app.route("/", methods=["GET", "POST"])
def home():
    username = session.get("username")
    return render_template("index.html", username=username)



@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


@app.route("/applications", methods=["GET", "POST"])
def applications():
    if "user_id" not in session:
        return redirect("/")

    today = date.today()
    if request.method == "POST":
        if request.form["action"] == "add":

            existing_application = JobApplication.query.filter_by(
                company=request.form["company"].title(),
                role_title=request.form["role_title"].title(),
                user_id=session["user_id"]
            ).first()

            if existing_application:
                flash("Job application already exists")
                return redirect(url_for("applications"))

            date_applied = None
            if request.form["date_applied"]:
                date_applied = datetime.strptime(request.form["date_applied"], "%Y-%m-%d").date()

            follow_up_date = None
            if request.form["follow_up_date"]:
                follow_up_date = datetime.strptime(request.form["follow_up_date"], "%Y-%m-%d").date()

            link = None
            if request.form["link"]:
                link = request.form["link"]

            new_application = JobApplication(
            company=request.form["company"].title(),
            role_title=request.form["role_title"].title(),
            status=request.form["status"],
            date_applied=date_applied,
            follow_up_date=follow_up_date,
            notes=request.form["notes"],
            link=link,
            user_id=session["user_id"]
        )
            db.session.add(new_application)
            db.session.commit()
            return redirect("/applications")

        elif request.form["action"] == "edit":
            application = JobApplication.query.filter_by(
                id=request.form["application_id"],
                user_id=session["user_id"]
            ).first()
            if application:
                application.company = request.form["company"].title()
                application.role_title = request.form["role_title"].title()
                application.status = request.form["status"]
                date_applied = None
                if request.form["date_applied"]:
                    date_applied = datetime.strptime(request.form["date_applied"], "%Y-%m-%d").date()
                application.date_applied = date_applied
                follow_up_date = None
                if request.form["follow_up_date"]:
                    follow_up_date = datetime.strptime(request.form["follow_up_date"], "%Y-%m-%d").date()
                application.follow_up_date = follow_up_date
                application.notes = request.form["notes"]
                application.link = request.form["link"]

                db.session.commit()
                flash("Application updated")
                return redirect(url_for("applications"))
            else:
                flash("Application not found")
                return redirect(url_for("applications"))

        elif request.form["action"] == "delete":
            application = JobApplication.query.filter_by(
                id=request.form["application_id"],
                user_id=session["user_id"]
            ).first()

            if application:
                db.session.delete(application)
                db.session.commit()
                flash("Application deleted")
                return redirect(url_for("applications"))

            return "application not found"

        elif request.form["action"] == "archive":
            application = JobApplication.query.filter_by(
                id=request.form["application_id"],
                user_id=session["user_id"]
            ).first()

            if application:
                application.archived = True
                db.session.commit()
                flash("Application archived.")
            else:
                flash("Application not found.")

            return redirect(url_for("applications"))

        elif request.form["action"] == "unarchive":
            application = JobApplication.query.filter_by(
                id=request.form["application_id"],
                user_id=session["user_id"]
            ).first()

            if application:
                application.archived = False
                db.session.commit()
                flash("Application restored")
            else:
                flash("Application not found.")

            return redirect(url_for("applications"))

    selected_status = request.args.get("status", "")
    selected_sort = request.args.get("sort", "")
    search_query = request.args.get("q", "").strip()
    show_archived = request.args.get("show_archived", "")
    edit_id = request.args.get("edit_id", type=int)


    query = JobApplication.query.filter_by(user_id=session["user_id"])

    if show_archived == "1":
        query = query.filter_by(archived=True)
    else:
        query = query.filter_by(archived=False)

    if selected_status:
        query = query.filter_by(status=selected_status)

    if search_query:
        query = query.filter(
            (JobApplication.company.ilike(f"%{search_query}%")) |
            (JobApplication.role_title.ilike(f"%{search_query}%"))
        )

    if selected_sort == "company":
        query = query.order_by(JobApplication.company.asc())
    elif selected_sort == "status":
        query = query.order_by(JobApplication.status.asc())
    elif selected_sort == "date_applied_newest":
        query = query.order_by(JobApplication.date_applied.desc())
    elif selected_sort == "date_applied_oldest":
        query = query.order_by(JobApplication.date_applied.asc())
    elif selected_sort == "follow_up_soonest":
        query = query.order_by(JobApplication.follow_up_date.asc())
    elif selected_sort == "follow_up_latest":
        query = query.order_by(JobApplication.follow_up_date.desc())

    job_applications = query.all()

    active_applications = JobApplication.query.filter_by(
        user_id=session["user_id"],
        archived=False
    ).all()

    overdue_followups = []
    due_today_followups = []
    upcoming_followups = []
    no_followup_date = []
    saved_applications = []
    applied_applications = []
    interview_applications = []
    offer_applications = []
    rejected_applications = []


    for application in active_applications:
        if application.follow_up_date == None:
            no_followup_date.append(application)

        elif application.follow_up_date < today:
            overdue_followups.append(application)

        elif application.follow_up_date == today:
            due_today_followups.append(application)

        elif application.follow_up_date > today:
            upcoming_followups.append(application)

    for application in active_applications:
        if application.status == "Saved":
            saved_applications.append(application)

        elif application.status == "Applied":
            applied_applications.append(application)

        elif application.status == "Interview":
            interview_applications.append(application)

        elif application.status == "Offer":
            offer_applications.append(application)

        elif application.status == "Rejected":
            rejected_applications.append(application)






    total_applications = len(active_applications)
    total_saved_applications = len(saved_applications)
    total_applied_applications = len(applied_applications)
    total_interview_applications = len(interview_applications)
    total_offer_applications = len(offer_applications)
    total_rejected_applications = len(rejected_applications)
    total_overdue_followups = len(overdue_followups)
    total_due_today_followups = len(due_today_followups)
    total_upcoming_followups = len(upcoming_followups)
    total_no_due_date_followups = len(no_followup_date)


    return render_template("applications.html", today=today,
                           job_applications=job_applications,overdue_followups=overdue_followups,
                           selected_status=selected_status, selected_sort=selected_sort, due_today_followups=due_today_followups,
                           upcoming_followups=upcoming_followups, no_followup_date=no_followup_date,
                           total_applications=total_applications, total_saved_applications=total_saved_applications,
                           total_applied_applications=total_applied_applications, total_interview_applications=total_interview_applications,
                           total_offer_applications=total_offer_applications,
                           total_rejected_applications=total_rejected_applications,
                           total_overdue_followups=total_overdue_followups,
                           total_due_today_followups=total_due_today_followups,
                           total_upcoming_followups=total_upcoming_followups,
                           total_no_due_date_followups=total_no_due_date_followups, edit_id=edit_id)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)