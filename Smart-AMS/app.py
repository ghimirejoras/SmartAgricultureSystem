# app.py

from flask import Flask, render_template, request, redirect, flash
from modules.farmer import Farmer
from modules.farm_task import FarmTask
from modules.transaction import Transaction
from modules.technician import Technician
from modules.management_system import AgricultureManagementSystem
from modules.pdf_generator import generate_pdf_for_farmer
import os

app = Flask(__name__)
app.secret_key = "supersecretkey"

system = AgricultureManagementSystem()


@app.route("/")
def index():
    return render_template("index.html", farmers=system.farmers)


@app.route("/add_farmer", methods=["GET", "POST"])
def add_farmer():
    if request.method == "POST":
        fid = request.form["farmer_id"]
        name = request.form["name"]
        ftype = request.form["farm_type"]
        image = request.files.get("image")

        image_path = None
        if image:
            uploads_dir = "uploads"
            os.makedirs(uploads_dir, exist_ok=True)
            image_path = os.path.join(uploads_dir, image.filename)
            image.save(image_path)

        existing_farmer = next((f for f in system.farmers if f.farmer_id == fid), None)
        if existing_farmer:
            existing_farmer.name = name
            existing_farmer.farm_type = ftype
            existing_farmer.image_path = image_path
            farmer = existing_farmer
        else:
            farmer = Farmer(fid, name, ftype, image_path)
            system.register_farmer(farmer)

        pdf_url = generate_pdf_for_farmer(farmer)
        flash(f"Farmer added/updated. PDF uploaded: {pdf_url}")
        return redirect("/")

    return render_template("add_farmer.html")


@app.route("/add_task", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        task_id = request.form["task_id"]
        description = request.form["description"]
        target_date = request.form["target_date"]
        farmer_id = request.form["farmer_id"]

        farmer = next((f for f in system.farmers if f.farmer_id == farmer_id), None)
        if not farmer:
            flash("Farmer not found.")
            return redirect("/add_task")

        task = FarmTask(task_id, description, target_date)
        farmer.assign_task(task)
        system.schedule_task(task)

        pdf_url = generate_pdf_for_farmer(farmer)
        flash(f"Task added/updated. PDF updated: {pdf_url}")
        return redirect("/")

    return render_template("add_task.html", farmers=system.farmers)


@app.route("/add_observation", methods=["GET", "POST"])
def add_observation():
    if request.method == "POST":
        farmer_id = request.form["farmer_id"]
        observation = request.form["observation"]

        farmer = next((f for f in system.farmers if f.farmer_id == farmer_id), None)
        if not farmer:
            flash("Farmer not found.")
            return redirect("/add_observation")

        farmer.log_observation(observation)
        pdf_url = generate_pdf_for_farmer(farmer)
        flash(f"Observation added. PDF updated: {pdf_url}")
        return redirect("/")

    return render_template("add_observation.html", farmers=system.farmers)


@app.route("/process_payment", methods=["GET", "POST"])
def process_payment():
    if request.method == "POST":
        txn_id = request.form["txn_id"]
        farmer_id = request.form["farmer_id"]
        service_type = request.form["service_type"]
        amount = float(request.form["amount"])

        farmer = next((f for f in system.farmers if f.farmer_id == farmer_id), None)
        if not farmer:
            flash("Farmer not found.")
            return redirect("/process_payment")

        txn = Transaction(txn_id, farmer, amount, service_type)
        system.process_payment(txn)
        farmer.transactions.append(txn)

        pdf_url = generate_pdf_for_farmer(farmer)
        flash(f"Payment processed. PDF updated: {pdf_url}")
        return redirect("/")

    return render_template("process_payment.html", farmers=system.farmers)


@app.route("/view_farmers")
def view_farmers():
    return render_template("view_farmers.html", farmers=system.farmers)


if __name__ == "__main__":
    app.run(debug=True)
