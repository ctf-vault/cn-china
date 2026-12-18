import os
import re
import time
import uuid
import threading
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from flask import Flask, request, session, jsonify, render_template_string

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(32).hex()

FLAG = os.environ.get("GZCTF_FLAG", "flag{test_flag}")
try:
    with open('/tmp/flag.txt', 'w') as f:
        f.write(FLAG)
except Exception:
    pass

CONTEST_SECONDS = 30

INDEX_HTML = r"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sumbit Your WriteUp</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,"Segoe UI",Roboto,"PingFang SC","Hiragino Sans GB",sans-serif;
    background:#1c2c3e;color:#e8eef7;min-height:100vh}
.navbar{background:#14202e;padding:14px 28px;display:flex;justify-content:space-between;
    align-items:center;border-bottom:1px solid #223044}
.brand{color:#4c8bf5;font-weight:700;font-size:20px;letter-spacing:.5px}
.nav-right span{margin-left:20px;color:#8aa0bd;cursor:pointer;font-size:14px}
.nav-right span:hover{color:#fff}
.container{max-width:860px;margin:36px auto;padding:0 20px}
.card{background:#14202e;border-radius:8px;margin-bottom:16px;padding:22px 26px;
    box-shadow:0 1px 3px rgba(0,0,0,.3)}
.chal-head{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px}
.chal-head h1{font-size:26px}
.tag{display:inline-block;padding:3px 10px;border-radius:4px;font-size:12px;margin-right:6px;
    background:#223044;color:#d8e2ef}
.tag.cat{background:#1e4b8c}.tag.pt{background:#b4382f}.tag.solves{background:#2a3b52}
.chal-desc{margin-top:14px;line-height:1.75;color:#cfd9e7}
.chal-desc code{background:#223044;padding:1px 6px;border-radius:3px;color:#f6c560}
.chal-desc .note{margin-top:10px;font-size:13px;color:#7e91ac}
.timer-card{text-align:center}
.tlabel{color:#7e91ac;letter-spacing:2px;font-size:12px;margin-bottom:6px}
.timer{font-family:Monaco,"Courier New",monospace;font-size:48px;font-weight:700;color:#f6c560}
.timer.low{color:#e45757;animation:pulse .9s infinite}
@keyframes pulse{50%{opacity:.5}}
label{display:block;margin-bottom:8px;color:#8aa0bd;font-size:13px;letter-spacing:1px}
textarea{width:100%;background:#0f1823;color:#e8eef7;border:1px solid #223044;border-radius:4px;
    padding:12px;font-family:Monaco,"Courier New",monospace;font-size:13px;resize:vertical}
.btn{padding:9px 20px;border:none;border-radius:4px;cursor:pointer;font-size:14px;margin-top:12px}
.btn.primary{background:#4c8bf5;color:#fff}
.btn.primary:hover{background:#3b78d9}
.btn.ghost{background:transparent;color:#8aa0bd;border:1px solid #2a3b52;margin-top:10px}
.btn.ghost:hover{color:#fff;border-color:#4c8bf5}
.notice{border-radius:8px;padding:22px 26px;margin-bottom:16px;text-align:center}
.notice.ok{background:#0e3d2d;border:1px solid #23a676}
.notice.fail{background:#3d0e0e;border:1px solid #d04a4a}
.notice h2{margin-bottom:10px}
.notice.fail h2{color:#fca5a5}
.notice code{display:inline-block;margin-top:10px;padding:10px 16px;background:rgba(0,0,0,.35);
    border-radius:4px;color:#f6c560;font-size:16px;word-break:break-all}
</style>
</head>
<body>
<nav class="navbar">
  <div class="brand">⚑ CTFd</div>
  <div class="nav-right">
    <span>Challenges</span><span>Scoreboard</span><span>Users</span><span>player#{{ uid_short }}</span>
  </div>
</nav>
<main class="container">
  <div class="card">
    <div class="chal-head">
      <h1>Mamba Out</h1>
      <div>
        <span class="tag cat">Web</span>
        <span class="tag pt">500</span>
        <span class="tag solves">0 solves</span>
      </div>
    </div>
    <div class="chal-desc">
      <p>比赛已进入最后三十秒。你必须在倒计时归零前
         <b>成功提交一份合法的WriteUp</b>。</p>
    </div>
  </div>

  <div class="card timer-card">
    <div class="tlabel">TIME REMAINING</div>
    <div class="timer" id="timer">00:30</div>
  </div>

  <div class="card">
    <label>Your WriteUp</label>
    <textarea id="wp" rows="8" placeholder="在此粘贴你的 WriteUp..."></textarea>
    <button id="submitBtn" class="btn primary">Submit WriteUp</button>
    <div id="msg" style="margin-top:12px;font-size:13px;color:#8aa0bd;min-height:18px;"></div>
  </div>

  <div id="flagBox" class="notice ok" style="display:none">
    <h2>🏆 WriteUp Accepted</h2>
    <p>你的 WriteUp 已成功归档。本题 FLAG：</p>
    <code id="flagText"></code>
  </div>
  <div id="mambaBox" class="notice fail" style="display:none">
    <h2>What Can I Say, Mamba Out.</h2>
    <button id="resetBtn" class="btn ghost">重新开始</button>
  </div>
</main>

<script>
const $ = (i)=>document.getElementById(i);
let T;
function fmt(s){
  s=Math.max(0,s|0);
  return String(s/60|0).padStart(2,"0")+":"+String(s%60).padStart(2,"0");
}
async function poll(){
  try{
    const d = await (await fetch("/api/status")).json();
    if(d.state==="win"){
      clearInterval(T); $("timer").textContent="--:--";
      $("flagBox").style.display="block"; $("flagText").textContent=d.flag;
      $("mambaBox").style.display="none";
      return;
    }
    if(d.state==="mamba"){
      clearInterval(T); $("timer").textContent="00:00";
      $("mambaBox").style.display="block";
      return;
    }
    $("timer").textContent=fmt(d.remaining);
    if(d.remaining<60) $("timer").classList.add("low");
    else $("timer").classList.remove("low");
  }catch(e){}
}
$("submitBtn").onclick = async ()=>{
  const c=$("wp").value; if(!c){$("msg").textContent="内容为空";return;}
  $("msg").textContent="提交中...";
  try{
    const d = await (await fetch("/api/submit",{method:"POST",
      headers:{"Content-Type":"application/x-www-form-urlencoded"},
      body:new URLSearchParams({content:c})})).json();
    $("msg").textContent=d.msg;
  }catch(e){ $("msg").textContent="网络错误"; }
};
$("resetBtn").onclick = async ()=>{
  await fetch("/api/reset",{method:"POST"});
  $("msg").textContent="";
  $("flagBox").style.display=$("mambaBox").style.display="none";
  $("timer").classList.remove("low");
  clearInterval(T);
  poll(); T=setInterval(poll,1000);
};
poll(); T=setInterval(poll,1000);
</script>
</body>
</html>
"""


review_tbl = {}
user_review = defaultdict(set)
user_draft = defaultdict(set)
db_lock = threading.Lock()


ai_lock = defaultdict(threading.Lock)



executor = ProcessPoolExecutor(max_workers=2)

def _has_nco26_flag(content: str) -> bool:
    RULE = re.compile(
        r"^([A-Za-z]*[0-9]*)*\s*(NCO26\{[^}]*\})\s*([A-Za-z]*[0-9]*)*$",
        re.DOTALL | re.IGNORECASE,
    )
    return bool(RULE.match(content))


@app.get("/robots.txt")
def robots():
    return "User-agent: *\nDisallow: /debug\n", 200, {"Content-Type": "text/plain"}


@app.get("/debug")
def debug():
    try:
        with open(__file__, "r") as f:
            return f.read(), 200, {"Content-Type": "text/plain; charset=utf-8"}
    except Exception:
        return "Unavailable", 500


def uid_of():
    if "uid" not in session:
        session["uid"] = str(uuid.uuid4())
        session["start"] = time.time()
    return session["uid"]


def _ins_review(uid, content):
    wid = str(uuid.uuid4())
    with db_lock:
        review_tbl[wid] = {
            "uid": uid, "content": content,
            "status": "reviewing", "ts": time.time(),
        }
        user_review[uid].add(wid)
    return wid


def _del_review(wid):
    with db_lock:
        w = review_tbl.pop(wid, None)
        if w:
            user_review[w["uid"]].discard(wid)


def user_has_wp(uid):
    with db_lock:
        return bool(user_review.get(uid))

@app.get("/")
def index():
    uid = uid_of()
    return render_template_string(INDEX_HTML, uid_short=uid[:8])


@app.post("/api/submit")
def submit():
    uid = uid_of()
    if time.time() - session["start"] > CONTEST_SECONDS:
        return jsonify(ok=False, msg="比赛已结束，无法提交"), 403
    content = (request.form.get("content") or "").strip()
    if not content:
        return jsonify(ok=False, msg="内容为空"), 400
    if len(content) > 512:
        return jsonify(ok=False, msg="WriteUp 超过 512 字限制"), 400

    lock = ai_lock[uid]
    wid = None
    if not lock.acquire(blocking=True, timeout=0.1):
        wid = _ins_review(uid, content)
        return jsonify(ok=True, msg="你的 WriteUp 已成功提交，待审核")
    try:
        has_flag = executor.submit(_has_nco26_flag, content).result(timeout=30)
        if not has_flag:
            _del_review(wid)
            return jsonify(ok=False, msg="WriteUp 里需要贴上 flag (NCO26{...})")
        if FLAG in content:
            return jsonify(ok=True, msg=f"恭喜你获得了 FLAG！{FLAG}")
        else:
            _del_review(wid)
            return jsonify(ok=False, msg="FLAG不对哦")
    finally:
        lock.release()


@app.get("/api/status")
def status():
    uid = uid_of()
    remaining = max(0, CONTEST_SECONDS - (time.time() - session["start"]))
    if user_has_wp(uid):
        return jsonify(state="win", flag=FLAG)
    if remaining > 0:
        return jsonify(state="running", remaining=int(remaining))
    return jsonify(state="mamba")


@app.post("/api/reset")
def reset():
    uid = uid_of()
    remaining = max(0, CONTEST_SECONDS - (time.time() - session["start"]))
    if remaining > 0:
        return jsonify(ok=False, msg="比赛尚未结束"), 403
    session["start"] = time.time()
    with db_lock:
        for wid in list(user_review.get(uid, set())):
            review_tbl.pop(wid, None)
        user_review[uid] = set()
        user_draft[uid] = set()
    ai_lock[uid] = threading.Lock()
    return jsonify(ok=True, msg="倒计时已重置，状态已清空")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005, threaded=True)