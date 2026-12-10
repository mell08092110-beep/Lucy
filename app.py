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
#menu { position:fixed; top:
