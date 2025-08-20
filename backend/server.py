import re
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# A list of programming languages and technologies to search for.
# This could be expanded or moved to a separate configuration file.
KEYWORDS = [
    'Python', 'Java', 'JavaScript', 'TypeScript', 'C++', 'C#', 'C', 'PHP', 'Ruby', 'Go',
    'Swift', 'Kotlin', 'Rust', 'Scala', 'Perl', 'Lua', 'Haskell', 'Elixir', 'Clojure',
    'React', 'Angular', 'Vue', 'Node.js', 'Django', 'Flask', 'Ruby on Rails', 'ASP.NET',
    'Spring', 'Hibernate', 'SQL', 'NoSQL', 'PostgreSQL', 'MySQL', 'MongoDB', 'Redis',
    'Docker', 'Kubernetes', 'AWS', 'Azure', 'Google Cloud', 'Terraform', 'Ansible',
    'HTML', 'CSS', 'Sass', 'Less'
]

@app.route('/analyze', methods=['POST'])
def analyze_text():
    data = request.get_json()
    text = data.get('text', '').lower()

    found_keywords = []
    for keyword in KEYWORDS:
        # Using word boundaries to avoid matching substrings
        if re.search(r'\b' + re.escape(keyword.lower()) + r'\b', text):
            found_keywords.append(keyword)

    return jsonify({'languages': found_keywords})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
