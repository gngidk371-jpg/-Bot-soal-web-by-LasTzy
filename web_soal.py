from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

# --- GANTI PAKE API KEY GROQ LO ---
GROQ_API_KEY = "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"

def tanya_ai(soal):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    data = {
        "model": "llama3-70b-8192",
        "messages": [
            {"role": "system", "content": "Jawab soal pilihan ganda ini dengan tegas (A/B/C/D) dan penjelasan singkat."},
            {"role": "user", "content": soal}
        ]
    }
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        return response.json()['choices'][0]['message']['content']
    return f"Error: {response.text}"

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Jawab Soal</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body { font-family: Arial; background: #1a1a2e; color: white; padding: 20px; }
        textarea { width: 100%; height: 150px; padding: 10px; border-radius: 8px; background: #16213e; color: white; border: 1px solid #0f3460; }
        button { background: #e94560; color: white; padding: 12px; border: none; border-radius: 8px; width: 100%; margin-top: 10px; font-size: 16px;}
        .hasil { margin-top: 20px; background: #16213e; padding: 15px; border-radius: 8px; white-space: pre-wrap; }
    </style>
</head>
<body>
    <h2>🤖 AI Jawab Soal PG</h2>
    <form method="POST">
        <textarea name="soal" placeholder="Paste soal PG di sini..." required></textarea>
        <button type="submit">Tanya AI</button>
    </form>
    {% if jawaban %}<div class="hasil"><strong>Jawaban:</strong><br>{{ jawaban }}</div>{% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    jawaban = None
    if request.method == 'POST':
        jawaban = tanya_ai(request.form['soal'])
    return render_template_string(HTML, jawaban=jawaban)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
