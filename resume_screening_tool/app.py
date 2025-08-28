
from flask import Flask, render_template_string
from app.main import match_resumes

app = Flask(__name__)

TEMPLATE = """
<!doctype html>
<title>Resume Screening Tool</title>
<h2>Top Candidates</h2>
<ol>
{% for name, score in candidates %}
  <li>{{ name }} - Score: {{ "%.2f"|format(score) }}</li>
{% endfor %}
</ol>
"""

@app.route('/')
def index():
    candidates = match_resumes()
    return render_template_string(TEMPLATE, candidates=candidates)

if __name__ == "__main__":
    app.run(debug=True)
