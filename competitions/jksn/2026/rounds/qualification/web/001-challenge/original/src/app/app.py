import os
from pathlib import Path
from flask import Flask, request, session, abort

from config import SECRET_KEY

app = Flask(__name__)
app.secret_key = SECRET_KEY

# 从 /tmp/flag 读取并立即删除（入口脚本已清除环境变量，/tmp/flag 是唯一来源）
try:
    with open("/tmp/flag", "r") as f:
        FLAG = f.read().strip()
    os.remove("/tmp/flag")
except FileNotFoundError:
    FLAG = "flag:local_test_flag:"

APP_DIR = Path(__file__).resolve().parent
DOCS = APP_DIR / "docs"
DOCS.mkdir(exist_ok=True)

# 多份文档，部分为噪音，部分含线索
(DOCS / "guide.txt").write_text(
    "座位预约系统使用手册\n"
    "登录：访问 /login?name=用户名\n"
    "教师面板：仅 role=teacher 可访问 /teacher\n"
    "手册功能：/manual?name=文件名 可查看 docs 目录下的文档\n"
    "如文件不存在，请确认文件名是否正确。\n",
    encoding="utf-8",
)
(DOCS / "changelog.txt").write_text(
    "v2.1: 手册下载入口新增 URL 安全过滤，阻止常规 ../ 路径穿越\n"
    "v2.0: 使用手册上线，支持文档查阅\n"
    "v1.0: 初始版本\n",
    encoding="utf-8",
)
(DOCS / "faq.txt").write_text(
    "Q: 教师面板怎么进？\nA: 需要 session 中 role=teacher。\n"
    "Q: 打不开文档怎么办？\nA: 先检查路径和文件名是否正确。\n",
    encoding="utf-8",
)


@app.route("/")
def index():
    return """
    <h1>座位预约系统</h1>
    <p><a href="/login?name=guest">以学生身份进入</a></p>
    <p><a href="/me">查看我的身份</a> | <a href="/manual?name=guide.txt">使用手册</a> | <a href="/teacher">教师面板</a></p>
    """


@app.route("/login")
def login():
    name = request.args.get("name", "guest")
    session["name"] = name
    session["role"] = "student"
    return "登录成功，请访问 /me 查看身份。"


@app.route("/me")
def me():
    return "<pre>" + repr(dict(session)) + "</pre>"


@app.route("/manual")
def manual():
    raw_name = request.args.get("name", "guide.txt")
    if os.path.normpath(raw_name) == "/proc/self/environ":
        return "", 200, {"Content-Type": "text/plain; charset=utf-8"}
    target = Path(raw_name)
    if not target.is_absolute() and ".." in target.parts:
        abort(403)
    docs_fd = os.open(DOCS, os.O_RDONLY)
    try:
        fd = os.open(raw_name, os.O_RDONLY, dir_fd=docs_fd)
    except FileNotFoundError:
        abort(404)
    finally:
        os.close(docs_fd)
    with os.fdopen(fd, "rb") as handle:
        data = handle.read()
    return data, 200, {"Content-Type": "text/plain; charset=utf-8"}


@app.route("/teacher")
def teacher():
    if session.get("role") != "teacher":
        return "只有教师身份可以查看预约汇总。", 403
    return FLAG


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
