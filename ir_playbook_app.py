"""
IR Playbook Tool

Purpose:
This application provides a structured, checklist-driven interface
to guide analysts through incident response workflows.
"""

from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    # Render the IR Playbook interface
    return render_template("ir_playbook.html")

if __name__ == "__main__":
    app.run(debug=True)

