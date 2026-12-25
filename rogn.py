import os
import json
import time
import math
import random
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

PORT = int(os.environ.get("PORT", "8765"))
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAVE_FILE = os.path.join(BASE_DIR, "rogn_local.json")
LOCK = threading.RLock()

ASSETS = {
    "gold":   {"name": "الذهب", "symbol": "XAU", "type": "metal", "typeName": "ملاذ آمن", "base": 3260, "vol": 0.007, "dec": 0},
    "copper": {"name": "النحاس", "symbol": "CU", "type": "metal", "typeName": "معدن صناعي", "base": 64.8, "vol": 0.011, "dec": 1},
    "iron":   {"name": "الحديد", "symbol": "FE", "type": "metal", "typeName": "صناعة وإنشاء", "base": 42.5, "vol": 0.010, "dec": 1},
    "tech":   {"name": "نسيج للتقنية", "symbol": "NTS", "type": "stock", "typeName": "تقنية وشرائح", "base": 520, "vol": 0.019, "dec": 2},
    "energy": {"name": "أفق للطاقة", "symbol": "AHR", "type": "stock", "typeName": "طاقة ومرافق", "base": 340, "vol": 0.016, "dec": 2}
}

MINE_TYPES = {
    "copper": {"name": "منجم النحاس", "resource": "copper", "price": 180000, "rate": 24, "crew": 4, "capacity": 1500,
               "machine_cost": 48000, "worker_cost": 20000, "storage_cost": 32000, "storage_add": 500,
               "desc": "مدخل ممتاز لعالم التعدين؛ إنتاج منتظم وخام يحتاجه قطاع البناء."},
    "iron":   {"name": "منجم الحديد", "resource": "iron", "price": 310000, "rate": 34, "crew": 5, "capacity": 2200,
               "machine_cost": 72000, "worker_cost": 27000, "storage_cost": 45000, "storage_add": 700,
               "desc": "إنتاج كثيف يرتبط بقطاع البنية التحتية والمصانع."},
    "gold":   {"name": "منجم الذهب", "resource": "gold", "price": 1250000, "rate": 1.35, "crew": 5, "capacity": 100,
               "machine_cost": 320000, "worker_cost": 95000, "storage_cost": 135000, "storage_add": 20,
               "desc": "استثمار ثقيل ورأس مال كبير؛ الذهب قليل الوزن عالي القيمة."}
}

JOBS = {
    "analysis": {"name": "تحليل محفظة استثمارية", "wage": 18000, "desc": "راجع أداء الأصول وقدّم توصية لمجلس إدارة صغير."},
    "site":     {"name": "إدارة عقد توريد", "wage": 29000, "desc": "نسّق توريد المواد لشركة مقاولات واستلم أجرك."},
    "board":    {"name": "عرض استراتيجي لمجلس الأعمال", "wage": 46000, "desc": "مهمة قيادية بعائد أعلى مخصصة لمن لديه خطة واضحة."}
}

CONFIG = {"assets": ASSETS, "mines": MINE_TYPES, "jobs": JOBS}

def now():
    return time.time()

def initial_state():
    prices, histories = {}, {}
    for key, asset in ASSETS.items():
        prices[key] = asset["base"]
        series = []
        for i in range(42):
            wave = math.sin(i / 4.2 + len(key)) * 0.008
            series.append(asset["base"] * (0.985 + wave + i * 0.0002))
        series[-1] = asset["base"]
        histories[key] = series

    first_mine = {"id": 1, "kind": "copper", "stock": 420.0, "capacity": MINE_TYPES["copper"]["capacity"],
                  "machines": 2, "workers": 8, "condition": 96.0, "last": now()}

    return {
        "cash": 380000, "bank": 620000,
        "holdings": {"gold": 3, "copper": 0, "iron": 0, "tech": 85, "energy": 50},
        "prices": prices, "history": histories, "last_market": now(), "market_open": True,
        "mines": [first_mine],
        "logs": [[time.strftime("%H:%M"), "تم تفعيل حسابك الاستثماري في بنك RØGN"],
                 [time.strftime("%H:%M"), "انتقلت ملكية منجم النحاس الأول إلى اسمك"]],
        "news": ["المستثمرون يترقبون بيانات الطلب العالمي على النحاس",
                 "شركات التقنية تواصل الاستثمار في مراكز البيانات",
                 "حالة السوق المبكرة تشير إلى تفاؤل حذر"],
        "admin_logs": ["النظام: تم اعتماد البيئة الاقتصادية", "النظام: فُتحت بورصة RØGN"],
        "work_ready": 0
    }

def load_state():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if "mines" in data and "prices" in data:
                return data
        except Exception:
            pass
    return initial_state()

state = load_state()

def save_state():
    temporary = SAVE_FILE + ".tmp"
    with open(temporary, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False)
    os.replace(temporary, SAVE_FILE)

def log_action(text):
    state["logs"].insert(0, [time.strftime("%H:%M"), text])
    state["logs"] = state["logs"][:35]

def admin_log(text):
    state["admin_logs"].insert(0, text)
    state["admin_logs"] = state["admin_logs"][:30]

def mine_rate(m):
    spec = MINE_TYPES[m["kind"]]
    needed = max(1, m["machines"] * spec["crew"])
    labor = min(1.0, m["workers"] / needed)
    return m["machines"] * spec["rate"] * labor * (m["condition"] / 100.0)

def produce():
    current = now()
    for m in state["mines"]:
        elapsed = max(0, min(4 * 3600, current - m.get("last", current)))
        made = mine_rate(m) * elapsed / 60.0
        m["stock"] = min(float(m["capacity"]), m["stock"] + made)
        m["last"] = current

def update_market():
    if not state["market_open"]:
        state["last_market"] = now()
        return
    current = now()
    elapsed = current - state.get("last_market", current)
    if elapsed < 4:
        return
    steps = max(1, min(20, int(elapsed // 4)))
    for key, asset in ASSETS.items():
        price = float(state["prices"][key])
        for _ in range(steps):
            movement = (random.random() - 0.49) * asset["vol"]
            pull = (asset["base"] - price) / asset["base"] * 0.012
            price *= 1 + movement + pull
            price = max(asset["base"] * 0.5, min(asset["base"] * 1.8, price))
            state["history"][key].append(price)
            state["history"][key] = state["history"][key][-48:]
        state["prices"][key] = round(price, 3)
    state["last_market"] = current

def find_mine(mine_id):
    for mine in state["mines"]:
        if mine["id"] == mine_id:
            return mine
    return None

def parse_positive_int(value):
    try:
        number = int(value)
        if number <= 0 or number > 1000000000:
            return None
        return number
    except Exception:
        return None

def execute_action(data):
    kind = data.get("type")

    if kind == "bank":
        amount = parse_positive_int(data.get("amount"))
        if not amount:
            return False, "اكتب مبلغًا صحيحًا أكبر من صفر."
        if data.get("mode") == "in":
            if amount > state["cash"]:
                return False, "السيولة الموجودة باليد لا تكفي."
            state["cash"] -= amount
            state["bank"] += amount
            log_action(f"إيداع {amount:,} عملة في حسابك البنكي")
            return True, "تم الإيداع وحفظ الحركة في السجل."
        if data.get("mode") == "out":
            if amount > state["bank"]:
                return False, "رصيدك البنكي لا يكفي."
            state["bank"] -= amount
            state["cash"] += amount
            log_action(f"سحب {amount:,} عملة من الحساب البنكي")
            return True, "تم السحب وأُضيف المبلغ إلى سيولتك."
        return False, "عملية بنكية غير معروفة."

    if kind == "trade":
        asset_id, qty, side = data.get("asset"), parse_positive_int(data.get("qty")), data.get("side")
        if asset_id not in ASSETS or not qty:
            return False, "الأصل أو الكمية غير صحيحة."
        if not state["market_open"]:
            return False, "التداول متوقف حاليًا بأمر إدارة السوق."
        unit_price, asset_name = state["prices"][asset_id], ASSETS[asset_id]["name"]
        if side == "buy":
            total = round(unit_price * qty)
            if total > state["cash"]:
                return False, f"تحتاج {total:,} عملة وسيولتك لا تكفي."
            state["cash"] -= total
            state["holdings"][asset_id] = state["holdings"].get(asset_id, 0) + qty
            log_action(f"شراء {qty} من {asset_name} مقابل {total:,} عملة")
            return True, f"نُفذت صفقة شراء {asset_name} فورًا."
        if side == "sell":
            owned = state["holdings"].get(asset_id, 0)
            if qty > owned:
                return False, "الكمية المطلوبة أكبر مما تملك."
            total = round(unit_price * qty)
            state["holdings"][asset_id] = owned - qty
            state["cash"] += total
            log_action(f"بيع {qty} من {asset_name} بقيمة {total:,} عملة")
            return True, "تم البيع ودخلت العائدات إلى سيولتك."
        return False, "نوع الصفقة غير صحيح."

    if kind == "work":
        job_id = data.get("job")
        if job_id not in JOBS:
            return False, "الوظيفة غير موجودة."
        remaining = state["work_ready"] - now()
        if remaining > 0:
            return False, f"فترة الراحة مستمرة؛ انتظر {math.ceil(remaining)} ثانية."
        wage = JOBS[job_id]["wage"]
        state["cash"] += wage
        state["work_ready"] = now() + 10
        log_action(f"إنجاز مهمة: {JOBS[job_id]['name']} بأجر {wage:,} عملة")
        return True, f"تم إنجاز المهمة وأُضيف {wage:,} عملة إلى حسابك."

    if kind == "buy_mine":
        mine_kind = data.get("mine_kind")
        if mine_kind not in MINE_TYPES:
            return False, "نوع المنجم غير موجود."
        spec = MINE_TYPES[mine_kind]
        if state["cash"] < spec["price"]:
            return False, f"تحتاج {spec['price']:,} عملة من السيولة لشراء هذا المنجم."
        state["cash"] -= spec["price"]
        new_id = max([m["id"] for m in state["mines"]] + [0]) + 1
        state["mines"].append({"id": new_id, "kind": mine_kind, "stock": 0.0, "capacity": spec["capacity"],
                                "machines": 1, "workers": spec["crew"], "condition": 100.0, "last": now()})
        log_action(f"شراء {spec['name']} الجديد بتكلفة {spec['price']:,} عملة")
        return True, "انتقلت ملكية المنجم إليك، وأصبح خط الإنتاج يعمل."

    if kind == "market_toggle":
        state["market_open"] = not state["market_open"]
        message = "أُعيد فتح التداول" if state["market_open"] else "أُوقف التداول مؤقتًا"
        admin_log(f"غرفة المالك: {message}")
        state["news"].insert(0, f"بيان رسمي: {message} في سوق RØGN")
        return True, message + "."

    if kind == "event":
        event = data.get("event")
        if event == "tech_boom":
            state["prices"]["tech"] *= 1.13; state["prices"]["energy"] *= 1.07
            news = "طفرة تقنية تقود الأسواق: شركات التقنية والطاقة تصعد بقوة"
        elif event == "gold_demand":
            state["prices"]["gold"] *= 1.1
            news = "تزايد الطلب على الملاذات الآمنة يدفع الذهب للارتفاع"
        elif event == "industrial":
            state["prices"]["copper"] *= 1.12; state["prices"]["iron"] *= 1.11
            news = "مشروعات البنية التحتية ترفع الطلب على النحاس والحديد"
        elif event == "shock":
            state["prices"]["tech"] *= 0.85; state["prices"]["energy"] *= 0.91
            news = "صدمة في الأسواق: أسهم التقنية تشهد موجة بيع واسعة"
        elif event == "calm":
            for key, asset in ASSETS.items():
                state["prices"][key] = state["prices"][key] * 0.7 + asset["base"] * 0.3
            news = "تدخلات هادئة تعيد السوق إلى مسار أكثر استقرارًا"
        else:
            return False, "الحدث غير معروف."
        state["news"].insert(0, news)
        state["news"] = state["news"][:12]
        admin_log(f"غرفة المالك: إطلاق حدث اقتصادي — {news}")
        return True, "تم إطلاق الحدث وانعكس أثره فورًا على الأسعار."

    if kind.startswith("m_"):
        try:
            mine_id = int(data.get("id"))
        except Exception:
            return False, "رقم المنجم غير صحيح."
        m = find_mine(mine_id)
        if not m:
            return False, "لم يتم العثور على هذا المنجم."
        spec = MINE_TYPES[m["kind"]]

        if kind == "m_sell":
            amount = m["stock"]
            if amount < 1:
                return False, "لا يوجد مخزون يكفي للبيع حاليًا."
            price = state["prices"][spec["resource"]]
            total = round(amount * price)
            m["stock"] = 0.0
            state["cash"] += total
            log_action(f"بيع مخزون المنجم #{m['id']} من {ASSETS[spec['resource']]['name']} بعائد {total:,} عملة")
            return True, f"بعت المخزون كاملًا بسعر السوق وربحت {total:,} عملة."

        if kind == "m_workers":
            cost = spec["worker_cost"]
            if state["cash"] < cost:
                return False, f"تحتاج {cost:,} عملة من السيولة."
            state["cash"] -= cost
            m["workers"] += 4
            log_action(f"تعاقد منجم #{m['id']} مع 4 عمال تشغيليين افتراضيين")
            return True, "انضم الفريق الجديد للعمل. تذكر: العمال يحتاجون آلات كافية للتشغيل."

        if kind == "m_machine":
            cost = spec["machine_cost"]
            if state["cash"] < cost:
                return False, f"تحتاج {cost:,} عملة من السيولة."
            state["cash"] -= cost
            m["machines"] += 1
            log_action(f"توسعة الآلات في منجم #{m['id']}")
            return True, "دخلت الآلة خط الإنتاج. تأكد من توفر عمالة كافية لتشغيلها."

        if kind == "m_storage":
            cost = spec["storage_cost"]
            if state["cash"] < cost:
                return False, f"تحتاج {cost:,} عملة من السيولة."
            state["cash"] -= cost
            m["capacity"] += spec["storage_add"]
            log_action(f"توسعة خزان منجم #{m['id']}")
            return True, "زِدنا سعة المخزن وسيستمر التجميع لفترة أطول."

        if kind == "m_repair":
            if m["condition"] >= 99.9:
                return False, "الآلات تعمل بكفاءة شبه كاملة حاليًا."
            cost = max(5000, round((100 - m["condition"]) * spec["price"] / 350))
            if state["cash"] < cost:
                return False, f"تكلفة الصيانة {cost:,} عملة وسيولتك لا تكفي."
            state["cash"] -= cost
            m["condition"] = 100
            log_action(f"صيانة شاملة لمنجم #{m['id']} بقيمة {cost:,} عملة")
            return True, "اكتملت الصيانة وعادت الكفاءة إلى 100%."

    return False, "هذا الإجراء غير معروف."

class Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, content, content_type):
        body = content.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/" or path == "/index.html":
            cfg = json.dumps(CONFIG, ensure_ascii=False)
            page = HTML.replace("__ROGN_CFG__", cfg)
            self.reply(200, page, "text/html")
            return
        if path == "/api/state":
            with LOCK:
                produce(); update_market(); save_state()
                snapshot = json.loads(json.dumps(state, ensure_ascii=False))
            self.reply(200, json.dumps({"ok": True, "state": snapshot}, ensure_ascii=False), "application/json")
            return
        self.reply(404, "Not found", "text/plain")

    def do_POST(self):
        if urlparse(self.path).path != "/api/action":
            self.reply(404, "Not found", "text/plain")
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            raw = self.rfile.read(min(length, 200000))
            data = json.loads(raw.decode("utf-8") or "{}")
        except Exception:
            self.reply(400, json.dumps({"ok": False, "message": "تعذر قراءة الطلب."}), "application/json")
            return
        with LOCK:
            produce(); update_market()
            ok, message = execute_action(data)
            save_state()
            snapshot = json.loads(json.dumps(state, ensure_ascii=False))
        self.reply(200, json.dumps({"ok": ok, "message": message, "state": snapshot}, ensure_ascii=False), "application/json")

    def log_message(self, fmt, *args):
        pass

HTML = r'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>RØGN — لعبة الاقتصاد</title>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
:root{--bg:#070d10;--card:#101b22;--line:rgba(223,192,119,.14);--line2:rgba(255,255,255,.065);--gold:#e3c57f;--gold2:#f2da9d;--emerald:#2ec9a0;--red:#ee7c86;--text:#f3f0e9;--muted:#8e9ea5;--soft:#c3ccd0}
*{box-sizing:border-box}
body{margin:0;color:var(--text);font-family:Tajawal,Arial,sans-serif;background:radial-gradient(circle at 90% 0%,rgba(36,133,108,.15),transparent 30%),radial-gradient(circle at 5% 50%,rgba(216,185,108,.055),transparent 28%),var(--bg);min-height:100vh;font-variant-numeric:tabular-nums}
button,input{font-family:inherit}button{cursor:pointer}
.side{position:fixed;right:0;top:0;bottom:0;width:260px;background:linear-gradient(180deg,#0f1a20,#080f14);border-left:1px solid var(--line);padding:25px 16px;z-index:20}
.brand{display:flex;align-items:center;gap:12px;padding:3px 10px 25px;border-bottom:1px solid var(--line2)}
.mark{width:48px;height:48px;border-radius:15px;background:linear-gradient(135deg,#f4d891,#ae833c);color:#17170f;display:grid;place-items:center;font-size:24px;font-weight:900;box-shadow:0 12px 35px rgba(227,197,127,.14)}
.brand h1{font-size:26px;margin:0}.brand small{font-size:9px;color:var(--gold);letter-spacing:2px}
.sideLabel{font-size:10px;color:#677982;margin:26px 13px 10px}
.navBtn{width:100%;border:0;background:transparent;color:#aab6bb;padding:13px 15px;border-radius:12px;text-align:right;margin:3px 0;font-weight:700;font-size:13px}
.navBtn span{display:inline-block;width:28px;color:var(--gold)}
.navBtn:hover{background:rgba(255,255,255,.035);color:#fff}
.navBtn.active{color:var(--gold2);background:linear-gradient(90deg,rgba(227,197,127,.15),rgba(227,197,127,.035));box-shadow:inset -3px 0 0 var(--gold)}
.serverInfo{position:absolute;bottom:20px;right:20px;left:20px;border:1px solid var(--line);border-radius:15px;padding:13px;font-size:11px}
.dot{display:inline-block;width:7px;height:7px;background:var(--emerald);border-radius:50%;box-shadow:0 0 12px var(--emerald);margin-left:7px}
.serverInfo small{color:var(--muted);display:block;margin-top:7px;line-height:1.7}
.main{margin-right:260px;padding-bottom:45px}
.top{position:sticky;top:0;z-index:15;height:76px;padding:0 30px;background:rgba(7,13,16,.84);backdrop-filter:blur(20px);display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line2)}
.top h2{margin:0;font-size:18px}.top small{color:var(--muted);font-size:10px}
.profile{display:flex;align-items:center;gap:9px;border:1px solid var(--line);padding:6px 11px;border-radius:13px;background:rgba(255,255,255,.025)}
.avatar{width:31px;height:31px;border-radius:9px;background:linear-gradient(135deg,#285a4e,#142c27);display:grid;place-items:center;color:var(--gold2)}
.ticker{overflow:hidden;border-bottom:1px solid var(--line2);background:#0b151b;padding:10px 24px;font-size:11px;color:var(--soft);white-space:nowrap}
.ticker b{color:#fff;margin-right:5px}
.wrap{max-width:1450px;margin:auto;padding:27px 30px}
.head{display:flex;justify-content:space-between;align-items:end;gap:14px;margin-bottom:20px}
.head h1{margin:5px 0;font-size:29px}.head p{margin:0;color:var(--muted);font-size:12px}
.eyebrow{color:var(--gold);font-size:10px;font-weight:800;letter-spacing:1.8px}
.hero{border:1px solid var(--line);border-radius:26px;padding:28px;margin-bottom:17px;position:relative;overflow:hidden;background:radial-gradient(circle at 15% 10%,rgba(227,197,127,.16),transparent 30%),linear-gradient(125deg,rgba(25,73,61,.63),rgba(15,25,31,.96) 56%,#2d271a)}
.hero:after{content:"R";position:absolute;left:25px;top:-100px;font-size:330px;font-weight:900;color:rgba(255,255,255,.025)}
.heroContent{position:relative;z-index:2;display:flex;justify-content:space-between;align-items:center;gap:24px}
.hero h2{font-size:34px;line-height:1.35;margin:10px 0}.hero p{max-width:660px;color:#b6c2c3;line-height:1.9;font-size:13px;margin:0}
.netLabel{font-size:11px;color:var(--muted)}.net{font-size:32px;font-weight:900;color:var(--gold2);margin:6px 0;white-space:nowrap}
.badges{display:flex;gap:7px;flex-wrap:wrap}
.badge{display:inline-block;border-radius:30px;padding:5px 10px;font-size:10px;background:rgba(46,201,160,.11);color:var(--emerald)}
.badge.gold{background:rgba(227,197,127,.11);color:var(--gold2)}.badge.red{background:rgba(238,124,134,.11);color:var(--red)}
.btn{border:1px solid var(--line);background:#18272f;color:var(--text);padding:11px 15px;border-radius:11px;font-weight:700;font-size:12px}
.btn:hover{border-color:rgba(227,197,127,.4)}
.btn.gold{background:linear-gradient(135deg,#f0d58f,#bc9247);color:#18160e;border:0}
.btn.green{background:rgba(46,201,160,.12);color:var(--emerald);border-color:rgba(46,201,160,.25)}
.btn.red{background:rgba(238,124,134,.12);color:var(--red);border-color:rgba(238,124,134,.23)}
.btn.small{padding:8px 11px;font-size:11px}
.actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:15px}
.card,.panel{background:linear-gradient(145deg,rgba(21,34,42,.97),rgba(12,21,27,.97));border:1px solid var(--line2);border-radius:20px;padding:19px}
.stat label{display:block;color:var(--muted);font-size:11px}.stat strong{display:block;font-size:23px;margin:9px 0}.stat small{font-size:10px;color:#8da39d}
.grid{display:grid;grid-template-columns:1.65fr 1fr;gap:14px;margin-bottom:14px}
.panelTitle{display:flex;align-items:center;justify-content:space-between;margin-bottom:14px}
.panelTitle h3{margin:0;font-size:15px}.panelTitle small{color:var(--muted);font-size:10px}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:12px}
.chip{border:1px solid var(--line2);background:#142129;color:var(--muted);padding:7px 11px;border-radius:9px;font-size:11px}
.chip.active{color:var(--gold2);border-color:var(--line);background:rgba(227,197,127,.1)}
.chart{width:100%;overflow:hidden;direction:ltr}.chart svg{width:100%;height:auto}
.up{color:var(--emerald)!important}.down{color:var(--red)!important}
.news{padding:12px 0;border-bottom:1px solid var(--line2);font-size:12px;line-height:1.8}.news:last-child{border:0}.news small{display:block;color:var(--muted);font-size:10px}
.row{display:flex;align-items:center;justify-content:space-between;gap:10px}
.listRow{padding:11px 0;border-bottom:1px solid var(--line2);font-size:12px}.listRow:last-child{border:0}
.assetGrid{display:grid;grid-template-columns:repeat(2,1fr);gap:13px}
.assetCard h3{font-size:18px;margin:8px 0 2px}.assetCard small{color:var(--muted)}
.iconBox{width:43px;height:43px;border-radius:13px;border:1px solid var(--line);background:linear-gradient(135deg,rgba(227,197,127,.17),transparent);display:grid;place-items:center;color:var(--gold2);font-size:11px;font-weight:900}
.price{font-size:30px;font-weight:900;margin:16px 0 4px;direction:ltr;text-align:right}
.qty{width:80px;background:#0a1318;color:#fff;border:1px solid var(--line);border-radius:9px;padding:9px;text-align:center}
.input{width:100%;background:#0a1318;color:#fff;border:1px solid var(--line);border-radius:11px;padding:13px;font-size:15px;margin:8px 0;outline:none}
.vault{border:1px solid var(--line);border-radius:24px;padding:26px;background:radial-gradient(circle at 15% 25%,rgba(227,197,127,.16),transparent 35%),linear-gradient(135deg,#17352f,#0e1b22)}
.vault .num{font-size:37px;color:var(--gold2);font-weight:900;margin:10px 0}
.progress{height:8px;border-radius:20px;background:#081015;overflow:hidden;margin:11px 0}.progress i{display:block;height:100%;background:linear-gradient(90deg,#25a982,#ecd080);border-radius:20px}
.mineShop{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:17px}
.shopCard .priceTag{font-size:21px;color:var(--gold2);font-weight:900;margin:13px 0}
.mineCard{overflow:hidden;padding:0;margin-bottom:15px}.mineBody{display:grid;grid-template-columns:330px 1fr}
.mineVisual{position:relative;min-height:280px;background:linear-gradient(145deg,#19332e,#0c171c)}.mineVisual svg{width:100%;height:100%;position:absolute;inset:0}
.mineVisualLabel{position:absolute;right:15px;top:15px;z-index:2}.mineInfo{padding:21px}
.statPills{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0}.statPills span{background:#0c171d;border:1px solid var(--line2);padding:7px 10px;border-radius:9px;font-size:11px}
.miniActions{display:flex;flex-wrap:wrap;gap:7px;margin-top:12px}
.notice{border:1px solid rgba(227,197,127,.23);background:rgba(227,197,127,.065);border-radius:14px;padding:14px;color:#e2d2aa;font-size:11px;line-height:1.9;margin-bottom:15px}
.adminGrid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
.log{padding:10px 0;border-bottom:1px solid var(--line2);font-size:11px;color:var(--soft)}
.mobileNav{display:none}
.toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,100px);z-index:200;background:#eed18b;color:#17150e;font-weight:800;font-size:12px;padding:12px 20px;border-radius:12px;max-width:90%;text-align:center;transition:.25s;box-shadow:0 20px 50px #000}
.toast.show{transform:translate(-50%,0)}.toast.bad{background:#ee7c86;color:#1c0e10}
@media(max-width:1050px){.kpis{grid-template-columns:repeat(2,1fr)}.grid{grid-template-columns:1fr}.mineShop{grid-template-columns:1fr 1fr}.mineBody{grid-template-columns:1fr}.mineVisual{min-height:230px}}
@media(max-width:720px){.side{display:none}.main{margin:0;padding-bottom:82px}.top{height:65px;padding:0 14px}.top h2{font-size:15px}.top small{display:none}.wrap{padding:17px 12px}.head h1{font-size:23px}.head p{font-size:11px}.hero{padding:22px 18px}.heroContent{flex-direction:column;align-items:flex-start}.hero h2{font-size:26px}.net{font-size:27px}.kpis{gap:8px}.card,.panel{padding:15px;border-radius:17px}.stat strong{font-size:17px}.assetGrid,.mineShop{grid-template-columns:1fr}.price{font-size:27px}.vault .num{font-size:29px}.mineBody{display:block}.mineVisual{min-height:215px}.mineInfo{padding:17px}.mobileNav{display:grid;grid-template-columns:repeat(5,1fr);position:fixed;right:0;left:0;bottom:0;height:68px;z-index:50;background:rgba(9,17,22,.97);border-top:1px solid var(--line)}.mobileNav button{border:0;background:transparent;color:#88989e;font-size:9px;font-weight:700}.mobileNav button b{display:block;font-size:18px;margin-bottom:3px}.mobileNav button.active{color:var(--gold2)}}
</style>
</head>
<body>
<aside class="side">
 <div class="brand"><div class="mark">R</div><div><h1>RØGN</h1><small>SOVEREIGN ECONOMY</small></div></div>
 <div class="sideLabel">مجلس الثروة</div>
 <button class="navBtn active" data-nav="home"><span>◈</span>المجلس الرئيسي</button>
 <button class="navBtn" data-nav="mines"><span>⛏</span>مناجمي وإنتاجي</button>
 <button class="navBtn" data-nav="market"><span>▥</span>السوق والاستثمار</button>
 <button class="navBtn" data-nav="bank"><span>▣</span>البنك والشغل</button>
 <div class="sideLabel">السيادة والتحكم</div>
 <button class="navBtn" data-nav="admin"><span>♛</span>غرفة المالك</button>
 <div class="serverInfo"><div><i class="dot"></i><b>متصل بخادم RØGN</b></div><small>بيانات اللعبة تُحفظ على الخادم<br>نسخة تأسيسية قابلة للتطوير</small></div>
</aside>
<div class="main">
 <header class="top"><div><h2 id="pageTitle">المجلس الرئيسي</h2><small>عالم RØGN الاقتصادي · موسم التأسيس</small></div>
 <div class="profile"><div class="avatar">R</div><div><b style="font-size:11px">المالك</b><small style="display:block;color:var(--gold)">أعلى صلاحية</small></div></div></header>
 <div class="ticker" id="ticker"></div>
 <main class="wrap" id="view"></main>
</div>
<nav class="mobileNav">
 <button class="active" data-nav="home"><b>◈</b>الرئيسية</button>
 <button data-nav="mines"><b>⛏</b>المناجم</button>
 <button data-nav="market"><b>▥</b>السوق</button>
 <button data-nav="bank"><b>▣</b>البنك</button>
 <button data-nav="admin"><b>♛</b>المالك</button>
</nav>
<div class="toast" id="toast"></div>

<script>
const CFG = __ROGN_CFG__;
let S = null;
const ui = {tab:"home", asset:"tech", filter:"all"};
const titles = {home:"المجلس الرئيسي",mines:"المناجم والإنتاج",market:"السوق والاستثمار",bank:"البنك والشغل",admin:"غرفة المالك"};
function fmt(n,dec=0){return Number(n).toLocaleString("en-US",{minimumFractionDigits:dec,maximumFractionDigits:dec})}
function priceText(id,p){const d=CFG.assets[id];return fmt(p===undefined?S.prices[id]:p,d.dec)}
function money(n){return fmt(Math.round(n))+' <small style="color:var(--gold);font-size:.45em">عملة</small>'}
function rate(m){const s=CFG.mines[m.kind];const need=Math.max(1,m.machines*s.crew);return m.machines*s.rate*Math.min(1,m.workers/need)*(m.condition/100)}
function portfolioValue(){return Object.keys(CFG.assets).reduce((sum,id)=>sum+(S.holdings[id]||0)*S.prices[id],0)}
function minesValue(){return S.mines.reduce((sum,m)=>{const s=CFG.mines[m.kind];return sum+s.price*.62+(m.machines-1)*s.machine_cost*.65+(m.workers-s.crew)*2500},0)}
function netWorth(){return S.cash+S.bank+portfolioValue()+minesValue()}
function change(id){const h=S.history[id]||[S.prices[id]];const first=h[Math.max(0,h.length-16)]||h[0];return (S.prices[id]/first-1)*100}
function changeHTML(id){const p=change(id);return `<b class="${p>=0?'up':'down'}" style="font-size:12px">${p>=0?'+':''}${p.toFixed(2)}%</b>`}
function spark(id,w=150,h=48,color){const values=S.history[id]||[1];const min=Math.min(...values),max=Math.max(...values),range=max-min||1;const points=values.map((v,i)=>`${(i/(values.length-1)*w).toFixed(1)},${(h-4-(v-min)/range*(h-10)).toFixed(1)}`).join(' ');return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><polyline points="${points}" fill="none" stroke="${color||'#e3c57f'}" stroke-width="2.2" stroke-linecap="round"/></svg>`}
function mainChart(id){const values=S.history[id]||[1],w=700,h=230;const min=Math.min(...values)*.997,max=Math.max(...values)*1.003,range=max-min||1;const coords=values.map((v,i)=>[i/(values.length-1)*w,h-20-(v-min)/range*(h-48)]);const pts=coords.map(p=>p.map(n=>n.toFixed(1)).join(',')).join(' ');return `<svg viewBox="0 0 ${w} ${h}" preserveAspectRatio="none"><defs><linearGradient id="chartFill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3c57f" stop-opacity=".27"/><stop offset="1" stop-color="#e3c57f" stop-opacity="0"/></linearGradient></defs>${[35,85,135,185].map(y=>`<line x1="0" x2="${w}" y1="${y}" y2="${y}" stroke="rgba(255,255,255,.055)" stroke-dasharray="5 8"/>`).join('')}<polygon points="0,${h} ${pts} ${w},${h}" fill="url(#chartFill)"/><polyline points="${pts}" fill="none" stroke="#e3c57f" stroke-width="3" stroke-linecap="round"/></svg>`}
function mineArt(m){const color=m.kind==="gold"?"#e6c66e":m.kind==="iron"?"#b7c2c8":"#d58d62";const id="sky"+m.id;return `<svg viewBox="0 0 420 300" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#294943"/><stop offset="1" stop-color="#0b171b"/></linearGradient></defs><rect width="420" height="300" fill="url(#${id})"/><circle cx="325" cy="62" r="60" fill="rgba(236,204,120,.08)"/><path d="M0 175 70 100 135 142 220 65 300 140 365 94 420 130V300H0Z" fill="#1d3532"/><path d="M0 215 85 155 150 190 245 125 335 190 420 150V300H0Z" fill="#132724"/><path d="M0 250 120 205 210 245 310 190 420 230V300H0Z" fill="#0b1718"/><path d="M230 218h130l-30 58H198z" fill="#071012" opacity=".85"/><g stroke="${color}" stroke-width="5" fill="none" opacity=".85"><path d="M126 205V80h54l20 125M105 91h105M153 80v120M140 104h30"/></g><rect x="73" y="208" width="72" height="28" rx="4" fill="${color}" opacity=".8"/><path d="M138 211l35 27h42l-12 12h-47l-35-21z" fill="#d6b063" opacity=".85"/><circle cx="88" cy="241" r="14" fill="#071013" stroke="${color}" stroke-width="5"/><circle cx="132" cy="241" r="14" fill="#071013" stroke="${color}" stroke-width="5"/><g fill="${color}" opacity=".8"><circle cx="263" cy="234" r="3"/><circle cx="283" cy="248" r="4"/><circle cx="301" cy="231" r="3"/></g></svg>`}

const pages = {
home(){const a=CFG.assets[ui.asset];return `
 <section class="hero"><div class="heroContent"><div>
  <div class="eyebrow">RØGN · سيادتك الاقتصادية</div>
  <h2>ابنِ ثروة تتحرك<br>في عالمٍ يتحرك بها.</h2>
  <p>منجمك ينتج خامًا حقيقيًا داخل اقتصاد اللعبة، وسعره يتأثر بالسوق. فلوسك ليست أرقامًا معلقة؛ احسب استثمارك، وتابع عملاتك وعائدك.</p>
  <div class="actions"><button class="btn gold" data-nav="mines">إدارة مناجمي</button><button class="btn" data-nav="market">دخول السوق</button></div>
 </div><div><div class="netLabel">صافي ثروتك المحسوبة من الأصول</div><div class="net">${money(netWorth())}</div>
 <div class="badges"><span class="badge gold">♛ المالك والمستثمر الأعلى</span><span class="badge">${S.mines.length} منجم تملكه</span></div></div></div></section>
 <section class="kpis">
  <div class="card stat"><label>السيولة الجاهزة</label><strong>${money(S.cash)}</strong><small>متاحة للشراء والتشغيل</small></div>
  <div class="card stat"><label>الرصيد في البنك</label><strong>${money(S.bank)}</strong><small>محفوظة في حسابك البنكي</small></div>
  <div class="card stat"><label>قيمة محفظتك السوقية</label><strong>${money(portfolioValue())}</strong><small>تتغير قيمتها مع الأسعار</small></div>
  <div class="card stat"><label>حالة سوق التداول</label><strong>${S.market_open?'<span class="up">مفتوح</span>':'<span class="down">متوقف</span>'}</strong><small>الأسعار تتحرك باستمرار</small></div>
 </section>
 <section class="grid">
  <div class="panel"><div class="panelTitle"><div><h3>الرسم اللحظي للسوق</h3><small>${a.name} · ${a.symbol}</small></div></div>
  <div class="chips">${Object.keys(CFG.assets).map(id=>`<button class="chip ${ui.asset===id?'active':''}" data-asset="${id}">${CFG.assets[id].name}</button>`).join('')}</div>
  <div class="row"><div style="font-size:27px;font-weight:900">${priceText(ui.asset)} <small style="color:var(--muted);font-size:11px">عملة</small></div>${changeHTML(ui.asset)}</div>
  <div class="chart">${mainChart(ui.asset)}</div></div>
  <div class="panel"><div class="panelTitle"><h3>أخبار الاقتصاد</h3><span class="badge">مباشر</span></div>
  ${S.news.slice(0,5).map((n,i)=>`<div class="news">${n}<small>${i===0?'آخر تحديث في السوق':'غرفة أخبار RØGN'}</small></div>`).join('')}</div>
 </section>`},
market(){const ids=Object.keys(CFG.assets).filter(id=>ui.filter==='all'||CFG.assets[id].type===ui.filter);return `<div class="head"><div><div class="eyebrow">قاعة التداول</div><h1>السوق والاستثمار</h1><p>اشترِ وبِع بسعر الخادم الحالي، والكمية تدخل محفظتك فورًا.</p></div>
 <span class="badge ${S.market_open?'':'red'}">${S.market_open?'التداول مفتوح':'التداول متوقف'}</span></div>
 <div class="chips"><button class="chip ${ui.filter==='all'?'active':''}" data-filter="all">كل السوق</button><button class="chip ${ui.filter==='metal'?'active':''}" data-filter="metal">المعادن والذهب</button><button class="chip ${ui.filter==='stock'?'active':''}" data-filter="stock">أسهم الشركات</button></div>
 <section class="assetGrid">${ids.map(id=>{const a=CFG.assets[id];return `<article class="panel assetCard"><div class="row"><div class="row" style="justify-content:flex-start"><div class="iconBox">${a.symbol}</div><div><h3>${a.name}</h3><small>${a.typeName}</small></div></div><span class="badge ${a.type==='stock'?'':'gold'}">${a.type==='stock'?'سهم':'معدن'}</span></div>
  <div class="price">${priceText(id)} <small style="font-size:11px;color:var(--muted)">عملة</small></div>
  <div class="row">${changeHTML(id)}<div>${spark(id,135,43,a.type==='stock'?'#55d6b2':'#e3c57f')}</div></div>
  <div class="row" style="margin-top:12px;font-size:11px;color:var(--muted)"><span>ملكك منه</span><b style="color:#fff">${fmt(S.holdings[id]||0)} وحدة</b></div>
  <div class="row" style="justify-content:flex-start;margin-top:13px"><input class="qty" id="qty-${id}" value="1" inputmode="numeric" aria-label="الكمية">
  <button class="btn gold small" data-trade="buy" data-id="${id}">شراء</button><button class="btn small" data-trade="sell" data-id="${id}">بيع</button></div></article>`}).join('')}</section>`},
mines(){const mineCards=S.mines.map(m=>{const s=CFG.mines[m.kind],a=CFG.assets[s.resource],r=rate(m),need=m.machines*s.crew;const stock=Math.floor(m.stock);return `<article class="panel mineCard"><div class="mineBody">
   <div class="mineVisual">${mineArt(m)}<div class="mineVisualLabel"><span class="badge gold">ملكية خاصة #${m.id}</span></div></div>
   <div class="mineInfo"><div class="panelTitle"><div><h3 style="font-size:22px;margin:0">${s.name} ${m.id===1?'«الأصيل»':''}</h3><small>ينتج: ${a.name} · الحالة الإنتاجية</small></div><span class="badge">${m.condition>45?'يعمل':'يحتاج صيانة'}</span></div>
   <div class="statPills"><span>السرعة: <b>${r.toFixed(1)}</b> وحدة/دقيقة</span><span>الآلات: <b>${m.machines}</b></span><span>العمال: <b>${m.workers}</b> / المطلوب ${need}</span><span>الجاهزية: <b>${Math.round(m.condition)}%</b></span></div>
   <div class="progress"><i style="width:${Math.min(100,m.stock/m.capacity*100)}%"></i></div>
   <div class="row" style="font-size:11px;color:var(--muted)"><div>المخزون: <b style="color:#fff">${fmt(stock)}</b> من ${fmt(m.capacity)}</div><div>سعر وحدة ${a.name}: <b style="color:var(--gold2)">${priceText(s.resource)}</b> عملة</div></div>
   <div class="miniActions">
    <button class="btn green small" data-ma="m_sell" data-id="${m.id}">بيع المخزون بسعر السوق</button>
    <button class="btn small" data-ma="m_machine" data-id="${m.id}">حفارة جديدة · ${fmt(s.machine_cost)}</button>
    <button class="btn small" data-ma="m_workers" data-id="${m.id}">+4 عمال افتراضيين · ${fmt(s.worker_cost)}</button>
    <button class="btn small" data-ma="m_storage" data-id="${m.id}">توسعة المخزن · ${fmt(s.storage_cost)}</button>
    <button class="btn small" data-ma="m_repair" data-id="${m.id}">صيانة ورفع الكفاءة</button>
   </div></div></div></article>`}).join('');
 return `<div class="head"><div><div class="eyebrow">الأصول الإنتاجية الحقيقية</div><h1>المناجم والموارد</h1><p>الخام يتجمع بمرور الوقت في الخادم، والربح يأتي من بيعه لا من طباعة المال.</p></div><span class="badge gold">صافي قيمة المناجم تقريبًا ${fmt(minesValue())}</span></div>
 <div class="notice">قاعدة واقعية داخل اللعبة: الآلات وحدها لا تكفي. إذا كانت الآلات أكثر مما يستطيع العمال تشغيله يعمل المنجم بجزء من طاقته، والمخزن الممتلئ يوقف تراكم فائض الإنتاج.</div>
 <div class="panelTitle"><h3>سوق شراء مناجم جديدة</h3><small>يمكنك امتلاك أكثر من منجم من كل نوع</small></div>
 <section class="mineShop">${Object.keys(CFG.mines).map(k=>{const s=CFG.mines[k];return `<div class="panel shopCard"><div class="eyebrow">${CFG.assets[s.resource].name}</div><h3 style="margin:8px 0">${s.name}</h3><p style="color:var(--muted);font-size:11px;line-height:1.8">${s.desc}</p>
  <div class="priceTag">${fmt(s.price)} <small style="font-size:11px">عملة</small></div>
  <small style="color:var(--muted)">إنتاج أساسي ${s.rate} وحدة/دقيقة · طاقم ${s.crew} عمال لكل آلة</small>
  <button class="btn gold" style="width:100%;margin-top:14px" data-buy-mine="${k}">شراء المنجم</button></div>`}).join('')}</section>
 <div class="panelTitle"><h3>مناجمك المملوكة الآن</h3><span class="badge">${S.mines.length} منجم</span></div>${mineCards}`},
bank(){const left=Math.max(0,Math.ceil(S.work_ready-Date.now()/1000));return `<div class="head"><div><div class="eyebrow">الخزينة والدخل</div><h1>البنك والشغل</h1><p>إيداعك وسحبك حقيقيان في بياناتك المحفوظة، وكل حركة تظهر في السجل.</p></div><span class="badge gold">بنك RØGN المركزي</span></div>
 <section class="grid">
  <div class="vault"><div class="eyebrow">الحساب الاستثماري الرئيسي</div><div style="margin-top:14px;color:var(--soft)">رصيدك داخل البنك</div><div class="num">${money(S.bank)}</div>
  <div class="row" style="font-size:12px;color:var(--soft)"><span>السيولة باليد:</span><b>${money(S.cash)}</b></div>
  <input class="input" id="bankAmount" inputmode="numeric" placeholder="اكتب المبلغ… مثال 50000">
  <div class="actions"><button class="btn gold" data-bank="in">إيداع في البنك</button><button class="btn" data-bank="out">سحب إلى السيولة</button></div></div>
  <div class="panel"><div class="panelTitle"><h3>السجل المالي</h3><small>آخر الحركات المسجلة</small></div>
  ${S.logs.slice(0,8).map(x=>`<div class="listRow"><b style="color:var(--gold);margin-left:8px">${x[0]}</b>${x[1]}</div>`).join('')}</div>
 </section>
 <div class="panelTitle" style="margin-top:22px"><h3>وظائف ومهام براتب فوري</h3><span class="badge" id="workStatus">${left?`فترة الراحة: ${left} ثانية`:'جاهز للعمل'}</span></div>
 <section class="kpis" style="grid-template-columns:repeat(3,1fr)">${Object.keys(CFG.jobs).map(id=>{const j=CFG.jobs[id];return `<div class="card"><h3 style="margin:0 0 8px">${j.name}</h3><p style="color:var(--muted);font-size:11px;line-height:1.8;min-height:40px">${j.desc}</p><div style="color:var(--gold2);font-size:22px;font-weight:900">${fmt(j.wage)} عملة</div><button class="btn gold" style="width:100%;margin-top:13px" data-work="${id}">نفّذ المهمة الآن</button></div>`}).join('')}</section>`},
admin(){return `<div class="head"><div><div class="eyebrow">غرفة السيادة</div><h1>غرفة المالك</h1><p>جرّب كيف يتصرف اقتصادك عندما تديره الإدارة.</p></div><span class="badge gold">♛ غرفة التحكم</span></div>
 <div class="notice">هذه الصلاحيات فعالة على بيانات اللعبة الحالية. لوحة إدارة اللاعبين المتعددين الحقيقية تجي في مرحلة الحسابات القادمة، وتكون محمية بصلاحيات الخادم وسجل رقابي.</div>
 <section class="grid">
  <div class="panel"><div class="panelTitle"><div><h3>التحكم بالسوق والأحداث</h3><small>الأثر يظهر فور الضغط</small></div><span class="badge">تحكم مباشر</span></div>
  <div class="adminGrid">
   <button class="btn gold" data-ev="tech_boom">⚡ طفرة التقنية</button>
   <button class="btn gold" data-ev="gold_demand">◆ طلب عالمي على الذهب</button>
   <button class="btn" data-ev="industrial">⛏ صعود المعادن الصناعية</button>
   <button class="btn red" data-ev="shock">↓ صدمة هبوط في الأسهم</button>
   <button class="btn" data-ev="calm">استعادة الاستقرار</button>
   <button class="btn ${S.market_open?'green':'red'}" data-market-toggle>${S.market_open?'إيقاف التداول مؤقتًا':'فتح التداول'}</button>
  </div></div>
  <div class="panel"><div class="panelTitle"><h3>السجل الرقابي</h3><small>من فعل ماذا</small></div>
  ${S.admin_logs.map(x=>`<div class="log">◈ ${x}</div>`).join('')}</div>
 </section>`}
};

function render(){if(!S)return;document.getElementById('view').innerHTML=pages[ui.tab]();document.getElementById('pageTitle').textContent=titles[ui.tab];document.querySelectorAll('.navBtn').forEach(b=>b.classList.toggle('active',b.dataset.nav===ui.tab));document.querySelectorAll('.mobileNav button').forEach(b=>b.classList.toggle('active',b.dataset.nav===ui.tab));renderTicker()}
function renderTicker(){if(!S)return;document.getElementById('ticker').innerHTML=Object.keys(CFG.assets).map(id=>`<span style="margin-left:28px">${CFG.assets[id].name} <b>${priceText(id)}</b> · ${changeHTML(id)}</span>`).join('')+`<span style="margin-left:25px;color:var(--gold)">● السوق ${S.market_open?'مفتوح':'متوقف'}</span>`}
function toast(text,bad){const t=document.getElementById('toast');t.textContent=text;t.className='toast show'+(bad?' bad':'');clearTimeout(toast.timer);toast.timer=setTimeout(()=>t.className='toast',2800)}
async function refresh(silent=true){try{const r=await fetch('/api/state',{cache:'no-store'});const data=await r.json();S=data.state;render()}catch(e){if(!silent)toast('تعذر الاتصال بالخادم. تأكد أن الخادم يعمل.',true)}}
async function act(payload){try{const r=await fetch('/api/action',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)});const data=await r.json();if(data.state)S=data.state;render();toast(data.message||'تم تنفيذ الإجراء.',!data.ok)}catch(e){toast('انقطع الاتصال بالخادم.',true)}}
document.addEventListener('click',e=>{
 const nav=e.target.closest('[data-nav]');if(nav){ui.tab=nav.dataset.nav;render();window.scrollTo(0,0);return}
 const a=e.target.closest('[data-asset]');if(a){ui.asset=a.dataset.asset;render();return}
 const f=e.target.closest('[data-filter]');if(f){ui.filter=f.dataset.filter;render();return}
 const trade=e.target.closest('[data-trade]');if(trade){const id=trade.dataset.id;const qty=document.getElementById('qty-'+id).value;act({type:'trade',asset:id,qty:qty,side:trade.dataset.trade});return}
 const bm=e.target.closest('[data-buy-mine]');if(bm){act({type:'buy_mine',mine_kind:bm.dataset.buyMine});return}
 const ma=e.target.closest('[data-ma]');if(ma){act({type:ma.dataset.ma,id:Number(ma.dataset.id)});return}
 const bank=e.target.closest('[data-bank]');if(bank){act({type:'bank',mode:bank.dataset.bank,amount:document.getElementById('bankAmount').value});return}
 const work=e.target.closest('[data-work]');if(work){act({type:'work',job:work.dataset.work});return}
 const mt=e.target.closest('[data-market-toggle]');if(mt){act({type:'market_toggle'});return}
 const ev=e.target.closest('[data-ev]');if(ev){act({type:'event',event:ev.dataset.ev});return}
});
setInterval(()=>{const el=document.getElementById('workStatus');if(!S||!el)return;const left=Math.max(0,Math.ceil(S.work_ready-Date.now()/1000));el.textContent=left?`فترة الراحة: ${left} ثانية`:'جاهز للعمل'},1000);
setInterval(()=>{if(document.hidden)return;refresh(true)},4500);
refresh(false);
</script>
</body>
</html>'''

if __name__ == "__main__":
    with LOCK:
        produce()
        save_state()
    server = Server(("0.0.0.0", PORT), Handler)
    print("SERVER RUNNING")
    print(f"PORT: {PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:

        server.server_close()
