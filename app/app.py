
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

APP_VERSION = "v2"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>DevOps Task Manager</title>
    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #101827;
            color: #f1f5f9;
        }

        header {
            background: #17243a;
            padding: 22px 8%;
            border-bottom: 1px solid #334155;
        }

        header h2 {
            margin: 0;
            color: #38bdf8;
        }

        .container {
            max-width: 850px;
            margin: 60px auto;
            padding: 20px;
        }

        .hero {
            margin-bottom: 35px;
        }

        .hero h1 {
            font-size: 36px;
            margin-bottom: 10px;
        }

        .hero p {
            color: #94a3b8;
        }

        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 18px;
        }

        .card {
            background: #1e293b;
            padding: 24px;
            border-radius: 12px;
            border: 1px solid #334155;
        }

        .card h3 {
            color: #38bdf8;
            margin-top: 0;
        }

        .status {
            display: inline-block;
            background: #14532d;
            color: #86efac;
            padding: 7px 12px;
            border-radius: 20px;
            font-size: 13px;
        }

        footer {
            text-align: center;
            color: #64748b;
            margin-top: 50px;
        }
    </style>
</head>

<body>
    <header>
        <h2>DevOps Task Manager</h2>
    </header>

    <main class="container">
        <section class="hero">
            <span class="status">● Application Running</span>
            <h1>Welcome to DevOps Dashboard</h1>
            <p>
                A Flask application deployed using Jenkins,
                Docker, Kubernetes and Argo CD.
            </p>
        </section>

        <section class="cards">
            <div class="card">
                <h3>Application</h3>
                <p>Task 22 CI/CD website</p>
            </div>

            <div class="card">
                <h3>Version</h3>
                <p>{{ version }}</p>
            </div>

            <div class="card">
                <h3>Environment</h3>
                <p>Development</p>
            </div>

            <div class="card">
                <h3>Deployment</h3>
                <p>Kubernetes + Argo CD</p>
            </div>
        </section>

        <footer>
            Task 22 | Automated CI/CD Pipeline
        </footer>
    </main>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, version=APP_VERSION)

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "version": APP_VERSION
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
