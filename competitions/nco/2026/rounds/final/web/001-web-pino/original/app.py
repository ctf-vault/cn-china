import os
import re
import subprocess
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

FLAG = os.environ.get("GZCTF_FLAG", "flag{test_flag_GZCTF_FLAG_not_set}")
try:
    with open("/tmp/flag.txt", "w") as f:
        f.write(FLAG)
except Exception:
    pass

# 合法目标校验：必须以 IPv4 地址或域名开头
TARGET_RE = re.compile(
    r"^(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}|([a-zA-Z0-9][-a-zA-Z0-9]*\.)+[a-zA-Z]{2,})"
)


@app.post("/api/ping")
def api_ping():
    data = request.get_json(force=True)
    target = (data.get("target") or "").strip()

    if not target:
        return jsonify(success=False, msg="请输入目标地址"), 400

    # ★ 必须以合法 IP 或域名开头
    if not TARGET_RE.match(target):
        return jsonify(success=False, msg="请输入有效的 IP 或域名"), 400

    for bad in [";", "&&", "||"]:
        target = target.replace(bad, "")

    cmd = f"ping -c 4 {target}"
    try:
        result = subprocess.check_output(
            cmd, shell=True, stderr=subprocess.STDOUT, text=True, timeout=15
        )
        return jsonify(success=True, msg="检测完成", output=result), 200
    except subprocess.TimeoutExpired:
        return jsonify(success=False, msg="检测超时"), 500
    except subprocess.CalledProcessError as e:
        return jsonify(success=False, msg="检测完成", output=e.output), 200


INDEX_HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>网络诊断中心</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,"Segoe UI",Roboto,"PingFang SC",sans-serif;
    background:#f7f7f7;color:#333;overflow:hidden;height:100vh}
#gameCanvas{display:block;width:100%;height:100%}
.card{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);
    background:#fff;border-radius:12px;padding:28px 32px;width:420px;
    max-width:90vw;box-shadow:0 8px 32px rgba(0,0,0,.12);z-index:10}
.card h1{font-size:20px;margin-bottom:6px;color:#555}
.card p{color:#888;font-size:13px;margin-bottom:16px}
.input-wrap{display:flex;gap:8px;margin-bottom:14px}
input{flex:1;padding:10px 12px;border:1px solid #ddd;border-radius:6px;font-size:14px}
input:focus{outline:none;border-color:#5aaafa}
button{padding:10px 18px;background:#5aaafa;color:#fff;border:none;border-radius:6px;
    cursor:pointer;font-size:14px;font-weight:600}
button:hover{background:#4a9aea}
.output{background:#f5f5f5;border-radius:6px;padding:12px;font-size:12px;
    font-family:Monaco,"Courier New",monospace;max-height:240px;overflow:auto;
    white-space:pre-wrap;color:#444;display:none}
#gameHint{margin-top:10px;font-size:13px;color:#e94560;text-align:center;
    font-weight:600;display:none}
.dino-egg{position:absolute;bottom:10px;right:10px;font-size:12px;color:#ccc;cursor:default}
</style>
</head>
<body>
<canvas id="gameCanvas"></canvas>

<div class="card">
  <h1>🌐 网络诊断中心</h1>
  <p>输入 IP 或域名，检测网络是否可达</p>
  <div class="input-wrap">
    <input type="text" id="target" placeholder="例如: 127.0.0.1 或 baidu.com">
    <button onclick="doPing()">开始检测</button>
  </div>
  <div class="output" id="output"></div>
  <div id="gameHint"></div>
</div>

<div class="dino-egg">v1.0</div>

<script>
// ---------- Canvas 小恐龙 ----------
const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');
let W, H;
function resize(){ W=canvas.width=innerWidth; H=canvas.height=innerHeight; }
resize(); window.addEventListener('resize', resize);

let gameStarted = false;
let gameRunning = false;
let score = 0;
let speed = 6;
let frame = 0;

const dino = {
    x: 60, y: 0, w: 40, h: 44,
    vy: 0, onGround: true, jumpPower: -13, gravity: 0.6,
    legFrame: 0
};
const groundY = H - 100;
dino.y = groundY - dino.h;

let obstacles = [];
let spawnTimer = 0;
let clouds = [];
for(let i=0;i<5;i++) clouds.push({x:Math.random()*W, y:50+Math.random()*100, s:0.5+Math.random()*0.5});

function drawDino(){
    const x=dino.x, y=dino.y, w=dino.w, h=dino.h;
    ctx.fillStyle = '#535353';
    ctx.fillRect(x+8, y+10, 24, 20);
    ctx.fillRect(x+18, y, 20, 18);
    ctx.fillStyle = '#fff';
    ctx.fillRect(x+30, y+4, 4, 4);
    ctx.fillStyle = '#535353';
    ctx.fillRect(x, y+16, 10, 6);
    if(gameRunning){
        const legOffset = dino.onGround ? (Math.floor(frame/6)%2)*8 : 0;
        ctx.fillRect(x+8, y+30, 8, 14);
        ctx.fillRect(x+22, y+30+legOffset, 8, 14-legOffset);
    } else {
        ctx.fillRect(x+8, y+30, 8, 14);
        ctx.fillRect(x+22, y+30, 8, 14);
    }
}

function drawCactus(ob){
    ctx.fillStyle = '#535353';
    const x=ob.x, y=ob.y, w=ob.w;
    ctx.fillRect(x+w*0.4, y, w*0.2, ob.h);
    ctx.fillRect(x, y+ob.h*0.3, w*0.4, w*0.15);
    ctx.fillRect(x, y+ob.h*0.3-w*0.35, w*0.15, w*0.35);
    ctx.fillRect(x+w*0.6, y+ob.h*0.4, w*0.4, w*0.15);
    ctx.fillRect(x+w*0.85, y+ob.h*0.4-w*0.3, w*0.15, w*0.3);
}

function drawGround(){
    ctx.strokeStyle = '#535353';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(0, groundY);
    for(let i=0;i<W;i+=10){
        const h = (i%20===0)?4:0;
        ctx.lineTo(i, groundY-h);
    }
    ctx.stroke();
    if(gameRunning){
        ctx.fillStyle = '#535353';
        for(let i=((frame*speed)%40);i<W;i+=40){
            ctx.fillRect(i, groundY+4, 2, 2);
        }
    }
}

function drawCloud(c){
    ctx.fillStyle = '#ccc';
    ctx.beginPath();
    ctx.arc(c.x, c.y, 15*c.s, 0, Math.PI*2);
    ctx.arc(c.x+18*c.s, c.y-5*c.s, 18*c.s, 0, Math.PI*2);
    ctx.arc(c.x+38*c.s, c.y, 15*c.s, 0, Math.PI*2);
    ctx.fill();
}

function updateGame(){
    if(!gameRunning) return;
    frame++;
    score += 0.05;
    if(frame%600===0) speed += 0.5;

    dino.vy += dino.gravity;
    dino.y += dino.vy;
    if(dino.y >= groundY - dino.h){
        dino.y = groundY - dino.h;
        dino.vy = 0;
        dino.onGround = true;
    } else {
        dino.onGround = false;
    }

    spawnTimer--;
    if(spawnTimer <= 0){
        const w = Math.random() > 0.5 ? 24 : 48;
        obstacles.push({x: W+20, y: groundY-40, w: w, h: 40, type: 'cactus'});
        spawnTimer = 60 + Math.random()*80;
    }

    for(let i=obstacles.length-1;i>=0;i--){
        obstacles[i].x -= speed;
        if(obstacles[i].x + obstacles[i].w < -20) obstacles.splice(i, 1);
    }

    for(let ob of obstacles){
        if(dino.x < ob.x+ob.w-4 && dino.x+dino.w > ob.x+4 &&
           dino.y < ob.y+ob.h-4 && dino.y+dino.h > ob.y+4){
            gameRunning = false;
            document.getElementById('gameHint').textContent = 'Game Over — 按空格键重新开始';
            document.getElementById('gameHint').style.display = 'block';
        }
    }

    for(let c of clouds){
        c.x -= 0.5;
        if(c.x < -60) c.x = W + 20;
    }
}

function draw(){
    ctx.clearRect(0,0,W,H);
    for(let c of clouds) drawCloud(c);
    drawGround();
    for(let ob of obstacles) drawCactus(ob);
    drawDino();
    ctx.fillStyle = '#888';
    ctx.font = '14px sans-serif';
    if(gameRunning || gameStarted){
        ctx.fillText('Score: '+Math.floor(score), W-100, 30);
    }
}

// ---------- 彩纸效果 ----------
let confetti = [];
const COLORS = ['#e94560','#5aaafa','#f6c560','#5ad3a0','#a855f7'];

function triggerConfetti(){
    for(let i=0;i<120;i++){
        confetti.push({
            x: Math.random()*W,
            y: -20 - Math.random()*200,
            w: 6 + Math.random()*6,
            h: 6 + Math.random()*6,
            color: COLORS[Math.floor(Math.random()*COLORS.length)],
            vy: 2 + Math.random()*3,
            vx: (Math.random()-0.5)*2,
            rot: Math.random()*360,
            vrot: (Math.random()-0.5)*10
        });
    }
}

function updateConfetti(){
    for(let i=confetti.length-1;i>=0;i--){
        let p = confetti[i];
        p.y += p.vy;
        p.x += p.vx;
        p.rot += p.vrot;
        if(p.y > H + 20) confetti.splice(i, 1);
    }
}

function drawConfetti(){
    for(let p of confetti){
        ctx.save();
        ctx.translate(p.x, p.y);
        ctx.rotate(p.rot * Math.PI/180);
        ctx.fillStyle = p.color;
        ctx.fillRect(-p.w/2, -p.h/2, p.w, p.h);
        ctx.restore();
    }
}

function loop(){
    updateGame();
    updateConfetti();
    draw();
    drawConfetti();
    requestAnimationFrame(loop);
}
loop();

function jump(){
    if(gameRunning && dino.onGround){
        dino.vy = dino.jumpPower;
    } else if(gameStarted && !gameRunning){
        // 按空格键开始游戏
        gameRunning = true;
        obstacles = [];
        score = 0;
        speed = 6;
        document.getElementById('gameHint').style.display = 'none';
    } else if(!gameRunning && gameStarted){
        // restart after game over
        gameRunning = true;
        obstacles = [];
        score = 0;
        speed = 6;
        document.getElementById('gameHint').style.display = 'none';
    }
}

window.addEventListener('keydown', e=>{
    if(e.code === 'Space'){
        e.preventDefault();
        jump();
    }
});

// ---------- Ping 检测 ----------
async function doPing(){
    const t = document.getElementById('target').value.trim();
    if(!t){ alert('请输入目标地址'); return; }
    const out = document.getElementById('output');
    const hint = document.getElementById('gameHint');
    out.style.display = 'block';
    out.textContent = '检测中...';
    hint.style.display = 'none';
    try{
        const r = await fetch('/api/ping',{
            method:'POST',
            headers:{'Content-Type':'application/json'},
            body: JSON.stringify({target: t})
        });
        const d = await r.json();
        out.textContent = d.output || d.msg;

        if(d.success){
            // ping 成功 → 放彩纸
            triggerConfetti();
            hint.textContent = '🎉 网络畅通！';
            hint.style.color = '#23a676';
            hint.style.display = 'block';
        } else {
            // ping 失败 → 提示可以开始游戏（按空格键才开始）
            hint.textContent = '⚠️ 网络似乎不通，按空格键开始小恐龙游戏！';
            hint.style.color = '#e94560';
            hint.style.display = 'block';
            gameStarted = true;
            gameRunning = false;
        }
    }catch(e){
        out.textContent = '请求失败: '+e;
    }
}
</script>
</body>
</html>"""


@app.get("/")
def index():
    return render_template_string(INDEX_HTML)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5007, threaded=True)