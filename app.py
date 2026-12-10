import os
from flask import Flask, request, jsonify, Response
from groq import Groq

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

HTML = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Lucy</title>
<style>
:root{--p:#7c3aed;--p2:#a855f7;--bg:#faf5ff;--lucy:#ede9fe;--txt:#1e1b2e;--side:#fff;--bord:#e9d5ff}
body.dark{--bg:#17111f;--lucy:#2a2038;--txt:#ede9fe;--side:#1e1629;--bord:#3b2a52}
*{box-sizing:border-box;margin:0;padding:0}body{font-family:system-ui;background:var(--bg);color:var(--txt);height:100vh;display:flex;flex-direction:column;overflow:hidden}
header{background:var(--side);border-bottom:1px solid var(--bord);padding:14px 16px;display:flex;align-items:center;gap:12px;z-index:20}
header h1{font-size:20px;color:var(--p)}#menuBtn{font-size:22px;background:none;border:none;cursor:pointer;color:var(--txt)}
#sidebar{position:fixed;left:-280px;top:0;width:280px;height:100%;background:var(--side);z-index:30;transition:.3s;padding:20px;box-shadow:2px 0 12px rgba(0,0,0,.15)}
#sidebar.open{left:0}#overlay{position:fixed;inset:0;background:rgba(0,0,0,.4);display:none;z-index:25}#overlay.show{display:block}
#chat{flex:1;overflow-y:auto;padding:16px;display:flex;flex-direction:column;gap:10px}
.msg{max-width:82%;padding:10px 14px;border-radius:18px;line-height:1.4;word-wrap:break-word}
.user{align-self:flex-end;background:var(--p);color:#fff}.lucy{align-self:flex-start;background:var(--lucy)}
#area{display:flex;gap:8px;padding:12px;background:var(--side);border-top:1px solid var(--bord)}
#inp{flex:1;padding:12px;border-radius:20px;border:1px solid var(--bord);background:var(--bg);color:var(--txt)}
#send{padding:12px 18px;border:none;border-radius:20px;background:var(--p);color:#fff;cursor:pointer}
.cor{width:38px;height:38px;border-radius:50%;border:2px solid #fff;cursor:pointer;margin:4px}
.btn{width:100%;padding:10px;margin-top:12px;border:1px solid var(--bord);border-radius:10px;background:var(--bg);color:var(--txt);cursor:pointer}
</style></head><body>
<div id="overlay" onclick="fechar()"></div>
<div id="sidebar"><h3>Configurações</h3><p style="margin:12px 0 6px">Trocar cor:</p>
<button class="cor" style="background:#7c3aed" onclick="setCor('#7c3aed','#a855f7')"></button>
<button class="cor" style="background:#ec4899" onclick="setCor('#ec4899','#f472b6')"></button>
<button class="cor" style="background:#2563eb" onclick="setCor('#2563eb','#60a5fa')"></button>
<button class="cor" style="background:#059669" onclick="setCor('#059669','#34d399')"></button>
<button class="cor" style="background:#ea580c" onclick="setCor('#ea580c','#fb923c')"></button>
<button class="btn" onclick="toggleDark()">Modo escuro / claro</button>
<button class="btn" onclick="limpar()">Limpar conversa</button>
<button class="btn" onclick="fechar()">Fechar</button></div>
<header><button id="menuBtn" onclick="abrir()">☰</button><h1>Lucy</h1></header>
<div id="chat"></div>
<div id="area"><input id="inp" placeholder="Digite sua mensagem..." onkeydown="if(event.key==='Enter')enviar()"><button id="send" onclick="enviar()">Enviar</button></div>
<script>
let hist=JSON.parse(localStorage.getItem('lucy_hist')||'[]');
function abrir(){document.getElementById('sidebar').classList.add('open');document.getElementById('overlay').classList.add('show')}
function fechar(){document.getElementById('sidebar').classList.remove('open');document.getElementById('overlay').classList.remove('show')}
function setCor(p,p2){document.documentElement.style.setProperty('--p',p);document.documentElement.style.setProperty('--p2',p2);localStorage.setItem('lucy_cor',p);localStorage.setItem('lucy_cor2',p2)}
function toggleDark(){document.body.classList.toggle('dark');localStorage.setItem('lucy_dark',document.body.classList.contains('dark'))}
function limpar(){hist=[];localStorage.removeItem('lucy_hist');document.getElementById('chat').innerHTML='';add('Oi! Eu sou a Lucy. Como posso te ajudar?','lucy')}
function add(t,c){let d=document.createElement('div');d.className='msg '+c;d.textContent=t;document.getElementById('chat').appendChild(d);document.getElementById('chat').scrollTop=999999;return d}
if(localStorage.getItem('lucy_cor'))setCor(localStorage.getItem('lucy_cor'),localStorage.getItem('lucy_cor2'));
if(localStorage.getItem('lucy_dark')==='true')document.body.classList.add('dark');
if(hist.length===0)add('Oi! Eu sou a Lucy. Como posso te ajudar?','lucy');else hist.forEach(m=>add(m.content,m.role==='user'?'user':'lucy'));
async function enviar(){let i=document.getElementById('inp');let t=i.value.trim();if(!t)return;add(t,'user');hist.push({role:'user',content:t});i.value='';let load=add('Digitando...','lucy');try{let r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({mensagem:t,historico:hist})});let d=await r.json();load.textContent=d.reply||'Sem resposta';hist.push({role:'assistant',content:d.reply});localStorage.setItem('lucy_hist',JSON.stringify(hist))}catch(e){load.textContent='Erro de conexão, tenta de novo'}}
</script></body></html>"""

@app.route('/')
def home():
    return Response(HTML, mimetype='text/html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json() or {}
    mensagem = data.get('mensagem','')
    historico = data.get('historico',[])
    msgs = [{"role":"system","content":"Você é a Lucy, uma assistente amigável, prestativa e natural em português brasileiro."}] + historico[-10:]
    try:
        resp = client.chat.completions.create(model="llama-3.3-70b-versatile", messages=msgs)
        return jsonify({"reply": resp.choices[0].message.content})
    except Exception as e:
        return jsonify({"reply": f"Erro: {str(e)}"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5000)))

    
