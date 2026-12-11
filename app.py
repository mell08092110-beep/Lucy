import os
from flask import Flask, request, jsonify
from groq import Groq

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

HTML = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Lucy</title>
<style>
:root {
  --bg: #fff0f6; --panel: #ffe0ec; --text: #7a2e5a;
  --accent: #ff6fb5; --accent2: #ffb3d9;
  --bubble-user: #ff6fb5; --bubble-bot: #ffffff; --border: #ffc2dd;
}
body.dark {
  --bg: #2b1626; --panel: #3d1f36; --text: #ffd6ea;
  --accent: #ff8fc7; --accent2: #ff6fb5;
  --bubble-user: #ff6fb5; --bubble-bot: #4a2742; --border: #6b3a5e;
}
* { box-sizing: border-box; font-family: 'Segoe UI', sans-serif; }
body { margin:0; background:var(--bg); color:var(--text); height:100dvh; display:flex; flex-direction:column; }
header { background:linear-gradient(135deg,var(--accent),var(--accent2)); color:white; padding:14px; display:flex; justify-content:space-between; align-items:center; box-shadow:0 4px 15px rgba(255,111,181,.4); }
header h1 { margin:0; font-size:22px; }
button { background:var(--accent); color:white; border:none; padding:10px 16px; border-radius:999px; cursor:pointer; font-weight:bold; }
#chat { flex:1; overflow-y:auto; padding:16px; padding-bottom:90px; display:flex; flex-direction:column; gap:10px; }
.msg { max-width:80%; padding:12px 16px; border-radius:22px; line-height:1.4; box-shadow:0 2px 8px rgba(0,0,0,.08); }
.user { align-self:flex-end; background:var(--bubble-user); color:white; border-bottom-right-radius:6px; }
.bot { align-self:flex-start; background:var(--bubble-bot); color:var(--text); border:1px solid var(--border); border-bottom-left-radius:6px; }
.input-area { position:fixed; bottom:0; left:0; right:0; display:flex; gap:10px; padding:12px; background:var(--panel); border-top:2px solid var(--border); z-index:999; }
.input-area input { flex:1; padding:12px 16px; border-radius:999px; border:2px solid var(--border); background:white; color:#7a2e5a; outline:none; font-size:16px; }
body.dark .input-area input { background:#2b1626; color:#ffd6ea; }

header { background:linear-gradient(135deg,var(--accent),var(--accent2)); color:white; padding:14px; display:flex; justify-content:space-between; align-items:center; }
header h1 { margin:0; font-size:22px; }
button { background:var(--accent); color:white; border:none; padding:10px 16px; border-radius:999px; cursor:pointer; font-weight:bold; }
#chat { flex:1; overflow-y:auto; padding:16px; padding-bottom:90px; display:flex; flex-direction:column; gap:10px; }
.msg { max-width:80%; padding:12px 16px; border-radius:22px; line-height:1.4; }
.user { align-self:flex-end; background:var(--bubble-user); color:white; }
.bot { align-self:flex-start; background:var(--bubble-bot); color:var(--text); border:1px solid var(--border); }
.input-area { position:fixed; bottom:0; left:0; right:0; display:flex; gap:10px; padding:12px; background:var(--panel); border-top:2px solid var(--border); z-index:999; }
.input-area input { flex:1; padding:12px 16px; border-radius:999px; border:2px solid var(--border); font-size:16px; }
#menu { display:none; position:fixed; top:0; right:0; width:260px; height:100dvh; background:var(--panel); padding:20px; z-index:1000; }
#menu.aberto { display:block; }
.cor { width:38px; height:38px; border-radius:50%; border:3px solid white; cursor:pointer; display:inline-block; margin:4px; } 
#frufru{position:fixed;top:60px;left:0;width:100%;text-align:center;font-size:22px;pointer-events:none;z-index:5;animation:flutuar 3s infinite;}
@keyframes flutuar{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
#chuva{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:4;overflow:hidden;}
.estrela{position:absolute;top:-20px;animation:cair 4s linear infinite;font-size:18px;}
@keyframes cair{to{transform:translateY(110vh) rotate(360deg);}}
#lua{position:fixed;top:60px;right:10px;font-size:110px;z-index:3;filter:drop-shadow(0 0 20px white) drop-shadow(0 0 40px #fff9c4);animation:girando 6s linear infinite;}
@keyframes girando{to{transform:rotate(360deg);}}
</style>
</head>
<body>
<div id="chuva"></div>
<div id="lua">✨🌙✨</div>
<header><h1>👑 Lucy ✨</h1><button onclick="toggleMenu()">☰</button></header>
<div id="menu">
<h3>🎀 Temas</h3>
<span class="cor" style="background:#ff6fb5" onclick="mudarCor('#ff6fb5','#ffb3d9')">💗</span>
<span class="cor" style="background:#b388ff" onclick="mudarCor('#b388ff','#e1bee7')">💜</span>
<span class="cor" style="background:#333" onclick="mudarCor('#333','#9e9e9e')">🖤</span>
<span class="cor" style="background:#66bb6a" onclick="mudarCor('#66bb6a','#c8e6c9')">💚</span>
<span class="cor" style="background:#64b5f6" onclick="mudarCor('#64b5f6','#bbdefb')">💙</span>
<br><br><button onclick="toggleDark()">🌙 Modo escuro / claro</button><br><br>
<button onclick="toggleMenu()">Fechar</button>
</div>
<div id="frufru">💗 ✨ 👑 ✨ 💗</div>
<div id="chat"></div>
<div class="input-area">
<input id="texto" placeholder="Digite sua mensagem, princesa... 💖" onkeydown="if(event.key==='Enter') enviar()">
<button onclick="enviar()">Enviar 💌</button>
</div>
<script>
function toggleMenu(){document.getElementById('menu').classList.toggle('aberto');}
function toggleDark(){document.body.classList.toggle('dark');}
function mudarCor(a,b){document.documentElement.style.setProperty('--accent',a);document.documentElement.style.setProperty('--accent2',b);document.documentElement.style.setProperty('--bubble-user',a);let e = {'#ff6fb5':'💗 ✨ 👑 ✨ 💗','#b388ff':'💜 ⭐ 👑 ⭐ 💜','#333':'🖤 ✨ 👑 ✨ 🖤','#66bb6a':'💚 🍀 👑 🍀 💚','#64b5f6':'💙 🫧 👑 🫧 💙'}; if(e[a]) document.getElementById('frufru').innerText = e[a];
document.getElementById('chuva').innerHTML='';for(let i=0;i<15;i++){let s=document.createElement('span');s.className='estrela';s.innerText=a=='#333'?'✨':a=='#ff6fb5'?'💗':a=='#b388ff'?'⭐':a=='#66bb6a'?'🍀':'🫧';s.style.left=Math.random()*100+'%';s.style.animationDelay=(Math.random()*4)+'s';document.getElementById('chuva').appendChild(s);}}
if(a=='#333'){document.body.style.background='radial-gradient(circle at 20% 30%, white 1px, transparent 1px), radial-gradient(circle at 70% 60%, white 1px, transparent 1px), radial-gradient(circle at 40% 80%, white 1px, transparent 1px), #000';document.body.style.backgroundSize='100px 100px, 150px 150px, 80px 80px';}else{document.body.style.background='';}

function addMsg(t,c){const d=document.createElement('div');d.className='msg '+c;d.innerText=t;document.getElementById('chat').appendChild(d);}
async function enviar(){const i=document.getElementById('texto');const m=i.value.trim();if(!m)return;addMsg(m,'user');i.value='';addMsg('Digitando... ✨','bot');const b=document.querySelectorAll('.bot');const u=b[b.length-1];try{const r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mensagem:m})});const d=await r.json();u.innerText=d.resposta||d.erro||'Sem resposta';}catch(e){u.innerText='Erro de conexão 💔';}}
addMsg('Olá! Eu sou a Lucy 👑✨ Como posso te ajudar hoje?','bot');
</script>
</body>
</html>
"""
@app.route('/')
def home():
    return HTML

@app.route('/chat', methods=['POST'])
def chat():
    try:
        dados = request.get_json()
        mensagem = dados.get('mensagem', '')
        resposta =client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "system", "content": "Você é a Lucy, uma assistente fofa, gentil e prestativa. Responda em português."},
                {"role": "user", "content": mensagem}
            ]
        )
        return jsonify({"resposta": resposta.choices[0].message.content})
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
