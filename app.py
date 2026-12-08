from flask import Flask
app = Flask(__name__)
@app.route("/")
def home():
    return """
    <h1>Welcome to My Flask Application!</h1>
    <p>This application is created using Python and Flask.</p>
    <a href="/about">About Us</a>
    """
@app.route("/about")
def about():
    return "<h1>About My Flask Application</h1><p>This is a project-level assignment.</p>"
@app.route("/health")
def health():
    return {"status": "Application is running successfully"}
@app.route("/contact")
def contact():
    return "<h1>Contact Us</h1><p>Email: flaskapp@example.com</p>"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    
