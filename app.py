from flask import Flask, render_template_string, request, jsonify
import random

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang='es'>
<head>
  <meta charset='utf-8'>
  <meta name='viewport' content='width=device-width, initial-scale=1'>
  <title>Chatbot Web</title>
  <style>
    body {
      font-family: Arial, sans-serif;
      background: linear-gradient(135deg, #0f172a, #1d4ed8);
      color: white;
      margin: 0;
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 100vh;
    }
    .chatbox {
      width: 90%;
      max-width: 700px;
      background: rgba(255,255,255,0.95);
      color: #111827;
      border-radius: 16px;
      overflow: hidden;
      box-shadow: 0 12px 30px rgba(0,0,0,0.25);
    }
    .header {
      background: #2563eb;
      color: white;
      padding: 16px;
      font-size: 20px;
      font-weight: bold;
    }
    .messages {
      height: 400px;
      overflow-y: auto;
      padding: 16px;
      background: #f8fafc;
    }
    .message {
      margin: 8px 0;
      padding: 10px 12px;
      border-radius: 10px;
      max-width: 80%;
    }
    .user { background: #dbeafe; margin-left: auto; }
    .bot { background: #e5e7eb; }
    .input-area {
      display: flex;
      padding: 12px;
      border-top: 1px solid #e5e7eb;
      background: white;
    }
    input {
      flex: 1;
      padding: 10px;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      font-size: 14px;
    }
    button {
      margin-left: 8px;
      padding: 10px 14px;
      border: none;
      border-radius: 8px;
      background: #2563eb;
      color: white;
      cursor: pointer;
    }
  </style>
</head>
<body>
  <div class='chatbox'>
    <div class='header'>🤖 Chatbot Web</div>
    <div class='messages' id='messages'></div>
    <div class='input-area'>
      <input id='userInput' placeholder='Escribe tu mensaje...' autocomplete='off'>
      <button onclick='sendMessage()'>Enviar</button>
    </div>
  </div>

  <script>
    const messages = document.getElementById('messages');
    const input = document.getElementById('userInput');

    function addMessage(text, sender) {
      const div = document.createElement('div');
      div.className = 'message ' + sender;
      div.textContent = text;
      messages.appendChild(div);
      messages.scrollTop = messages.scrollHeight;
    }

    function sendMessage() {
      const text = input.value.trim();
      if (!text) return;
      addMessage(text, 'user');
      input.value = '';
      fetch('/chat', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({message: text})
      })
      .then(res => res.json())
      .then(data => {
        addMessage(data.reply, 'bot');
      });
    }

    input.addEventListener('keydown', function(e) {
      if (e.key === 'Enter') sendMessage();
    });
  </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    text = (data.get('message') or '').strip()

    if not text:
        return jsonify({'reply': 'Escribe algo para empezar.'})

    responses = [
        f"Has dicho: {text}",
        "Estoy aquí para ayudarte.",
        "Puedes contarme más sobre lo que necesitas.",
        "¡Interesante! Cuéntame más.",
        "Soy un chatbot simple, pero puedo seguir la conversación."
    ]

    reply = random.choice(responses)
    return jsonify({'reply': reply})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
