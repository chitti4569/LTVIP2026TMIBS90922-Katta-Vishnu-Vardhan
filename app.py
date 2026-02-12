from flask import Flask, render_template

app = Flask(__name__)

# ================= HOME =================
@app.route("/")
def home():
    return render_template("index.html")

# ================= ABOUT =================
@app.route("/about")
def about():
    return render_template("about.html")

# ================= DASHBOARD =================
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")g
# ================= STORY =================
@app.route("/story")

def story():
    return render_template("story.html")

# ================= RUN APP =================
if __name__ == "__main__":
    app.run(debug=True)
user