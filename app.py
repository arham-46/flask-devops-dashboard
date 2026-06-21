from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>DevOps Dashboard</title>
        <style>
            body {
                font-family: Arial;
                margin: 0;
                background: linear-gradient(120deg, #1e3c72, #2a5298);
                color: white;
                text-align: center;
            }

            .container {
                margin-top: 80px;
            }

            .card {
                background: rgba(255,255,255,0.1);
                padding: 30px;
                margin: auto;
                width: 60%;
                border-radius: 15px;
                box-shadow: 0px 0px 20px rgba(0,0,0,0.3);
            }

            h1 {
                font-size: 40px;
            }

            .btn {
                padding: 10px 20px;
                background: #00c6ff;
                border: none;
                color: white;
                border-radius: 5px;
                margin-top: 20px;
                display: inline-block;
                text-decoration: none;
            }

            .footer {
                margin-top: 40px;
                font-size: 14px;
                opacity: 0.7;
            }
        </style>
    </head>

    <body>
        <div class="container">
            <div class="card">
                <h1>🚀 DevOps CI/CD Dashboard</h1>
                <p>Deployed using Jenkins + Docker + GitHub + AWS EC2</p>

                <p><b>Status:</b> Running Successfully ✅</p>
                <p><b>Pipeline:</b> Automated CI/CD Enabled 🔁</p>

                <a class="btn" href="#">View Deployment Info</a>

                <div class="footer">
                    Developed as DevOps Portfolio Project
                </div>
            </div>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
