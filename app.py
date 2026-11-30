from flask import Flask, request, jsonify, render_template_string
import os
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key=os.environ.get("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1")
HTML = """
<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>Lucy</title><meta name="viewport" content="width=device-width, initial-scale=1"></head>
<body style="font-family: sans-serif; padding: 20px;">
<h2>Lucy</h2>
<div id="chat"></div>
<input id="msg" placeholder="Fala com a Lucy..." style="width:70%; padding:10px;">
<button onclick="send()" style="padding:10px;">Enviar</button>
<script>
async function send(){
  let m = document.getElementById('msg').value;
  if(!m) return;
  document.getElementById('chat').innerHTML += '<p><b>Você:</b> '+m+'</p>';
  document.getElementById('msg').value='';
  let r = await fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({message:m})});
  let d = await r.json();
  document.getElementById('chat').innerHTML += '<p><b>Lucy:</b> '+d.reply+'</p>';
}
</script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    user_msg = request.json.get('message','')
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "Você é a Lucy, uma assistente pessoal brasileira, carinhosa e prestativa."},
            {"role": "user", "content": user_msg}
        ]
    )
    return jsonify({"reply": response.choices[0].message.content})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
