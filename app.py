from flask import Flask, render_template, request, send_file
from ai_engine.threat_analyzer import analyze_threats
from utils.pdf_generator import generate_pdf

app = Flask(__name__)
latest_analysis = {}

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["GET", "POST"])
def analyze():

    if request.method == "POST":

        project_name = request.form["project_name"]
        description = request.form["description"]
        application_type = request.form["application_type"]
        technology_stack = request.form["technology_stack"]

        analysis = analyze_threats(description)
        global latest_analysis
        threats = analysis["threats"]
        summary = analysis["summary"]
        latest_analysis = {
            "project": {
        "name": project_name,
        "description": description,
        "application_type": application_type,
        "technology_stack": technology_stack
       },
        "summary": summary,
        "threats": threats
       }

        return render_template(
            "result.html",
            project_name=project_name,
            description=description,
            application_type=application_type,
            technology_stack=technology_stack,
            threats=threats,
            summary=summary
        )

    return render_template("analyze.html")

@app.route("/dashboard")
def dashboard():

    global latest_analysis

    # If no analysis yet
    if not latest_analysis:
        return render_template(
            "dashboard.html",
            threats=[],
            total=0,
            high=0,
            medium=0,
            low=0,
            overall="No Analysis",
            project_name="No Project Yet",
            application_type="N/A",
            technology_stack="N/A"
        )

    threats = latest_analysis["threats"]

    total = len(threats)

    high = len([t for t in threats if t["risk"] == "High"])
    medium = len([t for t in threats if t["risk"] == "Medium"])
    low = len([t for t in threats if t["risk"] == "Low"])

    if high > 0:
        overall = "High"
    elif medium > 0:
        overall = "Medium"
    else:
        overall = "Low"

    return render_template(
        "dashboard.html",

        threats=threats,
        total=total,
        high=high,
        medium=medium,
        low=low,
        overall=overall,

        project_name=latest_analysis["project"]["name"],
        application_type=latest_analysis["project"]["application_type"],
        technology_stack=latest_analysis["project"]["technology_stack"]
    

)
    threats = latest_analysis["threats"]

    total = len(threats)

    high = len([t for t in threats if t["risk"] == "High"])
    medium = len([t for t in threats if t["risk"] == "Medium"])
    low = len([t for t in threats if t["risk"] == "Low"])

    if high > 0:
        overall = "High"
    elif medium > 0:
        overall = "Medium"
    elif low > 0:
        overall = "Low"
    else:
        overall = "Safe"

    return render_template(
        "dashboard.html",
        threats=threats,
        total=total,
        high=high,
        medium=medium,
        low=low,
        overall=overall
    )


@app.route("/report")
def report():
    return render_template("report.html")

@app.route("/download-report")
def download_report():

    if not latest_analysis:
        return "No report available."

    generate_pdf(
        "Threat_Report.pdf",
        latest_analysis["project"],
        latest_analysis["summary"],
        latest_analysis["threats"]
    )

    return send_file(
        "Threat_Report.pdf",
        as_attachment=True
    )

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)