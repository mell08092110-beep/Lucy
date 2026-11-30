from flask import Flask, request, jsonify, render_template_string
import os
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key=os.environ.get("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1")

HTML = """
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Lucy</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root{--tema:#7c3aed;--bg:#f8f7ff;--card:#ffffff;--txt:#222222;--muted:#777777}
body.dark{--bg:#121212;--card:#1e1e1e;--txt:#eeeeee;--muted:#aaaaaa}
*{margin:0;padding:0;box-sizing:border-box;font-family:sans-serif}
body{background:var(--bg);color:var(--txt);height:100dvh;display:flex;overflow:hidden;position:relative}
.mandala{position:fixed;inset:-50%;z-index:0;opacity:.14;color:var(--tema);pointer-events:none;display:flex;align-items:center;justify-content:center;animation:girar 120s linear infinite}
.mandala svg{width:1200px;height:1200px}
@keyframes girar{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}
.sidebar{width:260px;background:var(--card);border-right:1px solid #ddd;padding:16px;display:flex;flex-direction:column;gap:12px;z-index:2;position:relative}
body.dark .sidebar{border-color:#333}
.logo{font-size:28px;font-weight:bold;color:var(--tema)}
.btn{padding:10px;border:none;border-radius:10px;background:var(--tema);color:white;cursor:pointer}
.btn2{padding:10px;border:1px solid var(--tema);border-radius:10px;background:transparent;color:var(--tema);cursor:pointer}
.history{flex:1;overflow-y:auto;font-size:14px}
.hist-item{padding:8px;border-radius:8px;cursor:pointer}
.hist-item:hover{background:var(--bg)}
.temas{display:flex;gap:8px}
.cor{width:26px;height:26px;border-radius:50%;cursor:pointer;border:2px solid white;box-shadow:0 0 0 1px #ccc}
.main{flex:1;display:flex;flex-direction:column;position:relative;z-index:1;height:100dvh}
.topo{padding:14px 18px;background:var(--card);display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #ddd}
body.dark .topo{border-color:#333}
#chat{flex:1;overflow-y:auto;padding:20px;display:flex;flex-direction:column;gap:12px}
.msg{max-width:75%;padding:12px 16px;border-radius:18px;line-height:1.4;white-space:pre-wrap;word-wrap:break-word}
.user{align-self:flex-end;background:var(--tema);color:white;border-bottom-right-radius:4px}
.lucy{align-self:flex-start;background:var(--card);border:1px solid #ddd;border-bottom-left-radius:4px}
body.dark .lucy{border-color:#333}
.input-area{padding:12px;background:var(--card);display:flex;gap:10px;border-top:1px solid #ddd;position:sticky;bottom:0;z-index:3}
body.dark .input-area{border-color:#333}
#msg{flex:1;padding:12px;border-radius:24px;border:1px solid #ccc;background:var(--bg);color:var(--txt);outline:none}
.send{background:var(--tema);color:white;border:none;padding:0 22px;border-radius:24px;cursor:pointer}
.menuBtn{display:none;background:none;border:none;font-size:22px;color:var(--txt);cursor:pointer}
@media(max-width:700px){.sidebar{position:fixed;left:-270px;top:57px;bottom:0;transition:.3s}.sidebar.open{left:0;box-shadow:2px 0 10px rgba(0,0,0,.2)} .menuBtn{display:block}.msg{max-width:88%}}
</style>
</head>
<body><div class="mandala">
<svg viewBox="0 0 200 200" fill="none" stroke="currentColor" stroke-width="0.5">
<circle cx="100" cy="100" r="95"/><circle cx="100" cy="100" r="85"/><circle cx="100" cy="100" r="70"/><circle cx="100" cy="100" r="55"/><circle cx="100" cy="100" r="40"/><circle cx="100" cy="100" r="25"/>
<g id="p"><path d="M100 5 L110 30 L100 55 L90 30 Z"/></g>
<use href="#p" transform="rotate(30 100 100)"/><use href="#p" transform="rotate(60 100 100)"/><use href="#p" transform="rotate(90 100 100)"/><use href="#p" transform="rotate(120 100 100)"/><use href="#p" transform="rotate(150 100 100)"/><use href="#p" transform="rotate(180 100 100)"/><use href="#p" transform="rotate(210 100 100)"/><use href="#p" transform="rotate(240 100 100)"/><use href="#p" transform="rotate(270 100 100)"/><use href="#p" transform="rotate(300 100 100)"/><use href="#p" transform="rotate(330 100 100)"/>
<g id="q"><circle cx="100" cy="25" r="8"/></g>
<use href="#q" transform="rotate(45 100 100)"/><use href="#q" transform="rotate(90 100 100)"/><use href="#q" transform="rotate(135 100 100)"/><use href="#q" transform="rotate(180 100 100)"/><use href="#q" transform="rotate(225 100 100)"/><use href="#q" transform="rotate(270 100 100)"/><use href="#q" transform="rotate(315 100 100)"/>
</svg>
</div>

<div class="sidebar" id="sidebar">
<div class="logo">✦ Lucy</div>
<button class="btn" onclick="novaConversa()">+ Nova conversa</button>
<div class="history" id="history"></div>
<div>
<div style="font-size:13px;color:var(--muted);margin-bottom:6px">Tema</div>
<div class="temas">
<div class="cor" style="background:#7c3aed" onclick="setTema('#7c3aed')"></div>
<div class="cor" style="background:#ec4899" onclick="setTema('#ec4899')"></div>
<div class="cor" style="background:#06b6d4" onclick="setTema('#06b6d4')"></div>
<div class="cor" style="background:#f59e0b" onclick="setTema('#f59e0b')"></div>
<div class="cor" style="background:#10b981" onclick="setTema('#10b981')"></div>
</div>
</div>
<button class="btn2" onclick="toggleDark()">🌙 Modo escuro</button>
</div>

<div class="main">
<div class="topo">
<button class="menuBtn" onclick="document.getElementById('sidebar').classList.toggle('open')">☰</button>
<b>Lucy</b>
<span style="font-size:13px;color:var(--muted)">online</span>
</div>
<div id="chat"></div>
<div class="input-area">
<input id="msg" placeholder="Fala com a Lucy..." onkeydown="if(event.key==='Enter')send()">
<button type="button" class="send" onclick=" enviarMsg()">Enviar 
</div>
</div>

<script>
let historico = JSON.parse(localStorage.getItem('lucy_hist')||'[]');let memoria=JSON.parse(localStorage.getItem('lucy_mem')||'[]');
function renderHistory(){
  let h=document.getElementById('history');
  h.innerHTML='';
  historico.slice().reverse().forEach(item=>{
    let d=document.createElement('div');
    d.className='hist-item';
    d.textContent=item.slice(0,35);
    d.onclick=()=>{document.getElementById('msg').value=item;};
    h.appendChild(d);
  });
}
function addMsg(texto,classe){
  let c=document.getElementById('chat');
  let d=document.createElement('div');
  d.className='msg '+classe;
  d.textContent=texto;
  c.appendChild(d);
  c.scrollTop=c.scrollHeight;
  return d;
}
async function enviarMsg(){
  let input=document.getElementById('msg');
  let m=input.value.trim();
  if(!m) return;
  addMsg(m,'user');
  historico.push(m);
  localStorage.setItem('lucy_hist',JSON.stringify(historico));
  renderHistory();
  input.value='';
  let loading=addMsg('Lucy está digitando...','lucy');
  try{
    let r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message:m, historico :memoria })});
    let d=await r.json();
    loading.textContent=d.reply||'Sem resposta';memoria.push.({role:'assistant',content:d.reply});localStorage.setItem('lucy_mem',JSON.stringify(memoria));
  }catch(e){
    loading.textContent='Erro ao conectar. Tenta de novo.';
  }
}
function novaConversa(){
  document.getElementById('chat').innerHTML='';
  addMsg('Oi! Sou a Lucy. Como posso te ajudar hoje?','lucy');
}
function setTema(cor){
document.documentElement.style.setProperty('--tema',cor);localStorage.setItem('lucy_tema',cor);}
 function toggleDark(){
  document.body.classList.toggle('dark');
  localStorage.setItem('lucy_dark',document.body.classList.contains('dark'));
}
let temaSalvo=localStorage.getItem('lucy_tema');
if(temaSalvo) setTema(temaSalvo);
if(localStorage.getItem('lucy_dark')==='true') document.body.classList.add('dark');
renderHistory();
novaConversa();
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
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "Você é a Lucy, uma assistente pessoal brasileira, carinhosa e prestativa."},
            {"role": "user", "content": user_msg}
        ]
    )
    return jsonify({"reply": response.choices[0].message.content})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000))) 
