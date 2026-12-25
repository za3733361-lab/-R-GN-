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

SAVE_FILE = os.path.join(BASE_DIR, "rogn_master_save.json")

LOCK = threading.RLock()



class Server(ThreadingHTTPServer):

    daemon_threads = True

    allow_reuse_address = True



# أسواق المال والأسهم والسلع

ASSETS = {

    "gold":   {"name": "سبائك الذهب الخالص", "symbol": "XAU", "base": 3400, "vol": 0.010},

    "copper": {"name": "خام النحاس الصناعي", "symbol": "CU",  "base": 72,   "vol": 0.014},

    "iron":   {"name": "حديد تسليح مقوّى",   "symbol": "FE",  "base": 48,   "vol": 0.012},

    "tech":   {"name": "سهم تقنية RØGN الذكية", "symbol": "ROGN", "base": 520, "vol": 0.022},

    "energy": {"name": "صندوق الطاقة والصناعة", "symbol": "ATOM", "base": 310, "vol": 0.016}

}



# مخططات المدينة

DISTRICTS = {

    "d1": {"name": "القطاع السكني (A-1)", "land_price": 50000},

    "d2": {"name": "داون تاون المال والأعمال (B-2)", "land_price": 250000},

    "d3": {"name": "الواجهة البحرية الملكية (C-3)", "land_price": 1000000}

}



# تصاميم المباني ثلاثية الأبعاد

BUILDINGS = {

    "house":     {"name": "فيلا مودرن",       "cost": 40000,   "rent": 1500,   "tier": 1, "desc": "تصميم معماري عصري وحديقة خاصة."},

    "apartment": {"name": "عمارة سكنية فاخرة", "cost": 180000,  "rent": 7500,   "tier": 2, "desc": "وحدات استثمارية بتدفق نقدي دائم."},

    "mall":      {"name": "مجمع تجاري ضخم",   "cost": 600000,  "rent": 28000,  "tier": 3, "desc": "محلات ومطاعم وأرباح تجارية مستمرة."},

    "tower":     {"name": "ناطحة سحاب RØGN",  "cost": 2800000, "rent": 130000, "tier": 4, "desc": "أعلى برج في العاصمة، أرباح خيالية ونفوذ سيادي."}

}



# المناجم والتعدين

MINE_SPECS = {

    "copper": {"name": "منجم النحاس", "cost": 150000, "rate": 30, "cap": 3000, "m_cost": 50000, "w_cost": 18000},

    "iron":   {"name": "منجم الحديد",  "cost": 280000, "rate": 50, "cap": 4500, "m_cost": 75000, "w_cost": 25000},

    "gold":   {"name": "منجم الذهب",   "cost": 1100000,"rate": 2.2,"cap": 350,  "m_cost": 300000,"w_cost": 95000}

}



# عالم الجريمة والسوق السوداء

CRIMES = {

    "hack":  {"name": "اختراق شبكة بنكية",     "reward": (3500, 10000),   "risk": 0.25, "jail": 25},

    "heist": {"name": "سطو مسلح على متجر مجوهرات", "reward": (28000, 70000), "risk": 0.45, "jail": 60},

    "vault": {"name": "تفجير خزانة البنك المركزي",  "reward": (130000, 500000), "risk": 0.72, "jail": 120}

}



# شبكة إحداثيات المدينة ثلاثية الأبعاد (3x3 Grid)

GRID_SLOTS = [

    (-1, -1), (0, -1), (1, -1),

    (-1,  0), (0,  0), (1,  0),

    (-1,  1), (0,  1), (1,  1)

]



def now(): return time.time()



def initial_state():

    prices, hist = {}, {}

    for k, v in ASSETS.items():

        prices[k] = v["base"]

        hist[k] = [v["base"]] * 25

    return {

        "cash": 250000,

        "bank": 300000,

        "loan": 0,

        "jail_until": 0,

        "prices": prices,

        "history": hist,

        "last_market": now(),

        "holdings": {k: 0 for k in ASSETS},

        "lands": [

            {"id": 1, "district": "d1", "grid_idx": 4, "building": "house", "rent_pool": 0, "last_rent": now()}

        ],

        "mines": [

            {"id": 1, "kind": "copper", "stock": 250.0, "machines": 1, "workers": 4, "last": now()}

        ],

        "logs": [

            [time.strftime("%H:%M"), "تم تشغيل محرك RØGN 3D Studio بنجاح."],

            [time.strftime("%H:%M"), "تم حجز صك الأرض التأسيسية رقم #1 في المخطط ثلاثي الأبعاد."]

        ]

    }



def load_state():

    if os.path.exists(SAVE_FILE):

        try:

            with open(SAVE_FILE, "r", encoding="utf-8") as f:

                d = json.load(f)

                if "lands" in d and "cash" in d: return d

        except Exception: pass

    return initial_state()



state = load_state()



def save_state():

    tmp = SAVE_FILE + ".tmp"

    with open(tmp, "w", encoding="utf-8") as f:

        json.dump(state, f, ensure_ascii=False)

    os.replace(tmp, SAVE_FILE)



def log_msg(txt):

    state["logs"].insert(0, [time.strftime("%H:%M"), txt])

    state["logs"] = state["logs"][:30]



def run_simulation():

    curr = now()

    # 1. تدفق إيجارات العقارات

    for l in state["lands"]:

        if l.get("building") and l["building"] in BUILDINGS:

            b = BUILDINGS[l["building"]]

            elapsed = curr - l.get("last_rent", curr)

            l["rent_pool"] = round(l.get("rent_pool", 0) + (b["rent"]/60.0)*(elapsed/2.0), 1)

            l["last_rent"] = curr



    # 2. إنتاج المناجم

    for m in state["mines"]:

        s = MINE_SPECS[m["kind"]]

        elapsed = curr - m.get("last", curr)

        eff = min(1.0, m["workers"] / max(1, m["machines"] * 4))

        yield_rate = (m["machines"] * s["rate"] * eff) / 60.0

        m["stock"] = min(float(s["cap"]), m["stock"] + yield_rate * elapsed)

        m["last"] = curr



    # 3. نبض البورصة الحي

    if (curr - state.get("last_market", curr)) >= 3.0:

        for k, a in ASSETS.items():

            p = float(state["prices"][k])

            p *= 1 + (random.random() - 0.492) * a["vol"]

            p = max(a["base"] * 0.4, min(a["base"] * 2.8, p))

            state["prices"][k] = round(p, 1)

            state["history"][k].append(p)

            state["history"][k] = state["history"][k][-25:]

        state["last_market"] = curr



def execute_action(d):

    t = d.get("type")

    

    if now() < state.get("jail_until", 0) and t not in ["bail", "status"]:

        return False, f"أنت بالسجن! متبقي: {int(state['jail_until'] - now())} ثانية أو ادفع الكفالة."



    if t == "bail":

        if now() >= state.get("jail_until", 0): return False, "أنت طليق بالفعل."

        if state["cash"] < 40000: return False, "الكفالة 40,000 عملة وسيولتك لا تكفي."

        state["cash"] -= 40000

        state["jail_until"] = 0

        log_msg("تم سداد كفالة 40,000 عملة وإخلاء سبيلك فوراً.")

        return True, "خرجت من السجن بنجاح! احذر من الدوريات."



    if t == "bank_op":

        try: amt = int(d.get("amt", 0))

        except Exception: return False, "المبلغ غير صالح."

        if amt <= 0: return False, "أدخل مبلغاً صحيحاً أكبر من صفر."

        if d.get("mode") == "in":

            if amt > state["cash"]: return False, "الكاش باليد لا يكفي."

            state["cash"] -= amt; state["bank"] += amt

            log_msg(f"إيداع بنكي بقيمة +{amt:,} عملة.")

            return True, "تم حفظ الأموال بالخزينة الملكية."

        else:

            if amt > state["bank"]: return False, "رصيد البنك لا يكفي."

            state["bank"] -= amt; state["cash"] += amt

            log_msg(f"سحب كاش بقيمة {amt:,} عملة.")

            return True, "تم السحب إلى كاشك بنجاح."



    if t == "take_loan":

        if state["loan"] > 0: return False, "لديك قرض غير مسدد حالياً."

        try: amt = int(d.get("amt", 0))

        except Exception: amt = 0

        if amt not in [150000, 500000, 1500000]: return False, "مبلغ القرض غير مطابق للخيارات."

        state["loan"] = int(amt * 1.18)

        state["cash"] += amt

        log_msg(f"استلام تمويل مصرفي +{amt:,} (الدين: {state['loan']:,}).")

        return True, f"تم إيداع القرض بحسابك. المبلغ المطلوب سداده: {state['loan']:,} عملة."



    if t == "pay_loan":

        if state["loan"] <= 0: return False, "ليس عليك أي ديون مسجلة."

        if state["cash"] < state["loan"]: return False, "لا تملك الكاش الكافي لسداد الدين."

        state["cash"] -= state["loan"]

        log_msg(f"سداد كامل الدين البنكي ({state['loan']:,} عملة).")

        state["loan"] = 0

        return True, "تم تصفية القرض وسجلك الائتماني ممتاز!"



    if t == "buy_land":

        dist_id = d.get("district")

        if dist_id not in DISTRICTS: return False, "المخطط غير موجود."

        price = DISTRICTS[dist_id]["land_price"]

        if state["cash"] < price: return False, f"تحتاج {price:,} عملة لشراء صك الأرض."

        

        used_slots = [l.get("grid_idx", 0) for l in state["lands"]]

        free_slots = [i for i in range(len(GRID_SLOTS)) if i not in used_slots]

        if not free_slots:

            return False, "العاصمة ممتلئة بالكامل! لا توجد أراضٍ فضاء متبقية حالياً."



        state["cash"] -= price

        new_id = max([l["id"] for l in state["lands"]] + [0]) + 1

        chosen_slot = free_slots[0]



        state["lands"].append({

            "id": new_id, "district": dist_id, "grid_idx": chosen_slot,

            "building": None, "rent_pool": 0, "last_rent": now()

        })

        log_msg(f"شراء صك الأرض #{new_id} في {DISTRICTS[dist_id]['name']}.")

        return True, "مبروك! تم تسجيل الصك باسمك وتثبيت موقعك بالخريطة 3D."



    if t == "build_property":

        try: l_id = int(d.get("land_id"))

        except Exception: return False, "رقم الصك خاطئ."

        land = next((l for l in state["lands"] if l["id"] == l_id), None)

        if not land or land.get("building"): return False, "الأرض غير متوفرة أو مشيدة بالفعل."

        b_kind = d.get("building")

        if b_kind not in BUILDINGS: return False, "المشروع غير معتمد."

        cost = BUILDINGS[b_kind]["cost"]

        if state["cash"] < cost: return False, f"تكلفة التشييد {cost:,} عملة."

        

        state["cash"] -= cost

        land["building"] = b_kind

        land["rent_pool"] = 0

        land["last_rent"] = now()

        log_msg(f"تشييد [{BUILDINGS[b_kind]['name']}] على صك #{land['id']}!")

        return True, "تم تشييد المبنى وارتفع مجسمه الآن في المدينة ثلاثية الأبعاد!"



    if t == "collect_rent":

        try: l_id = int(d.get("land_id"))

        except Exception: return False, "رقم الصك خاطئ."

        land = next((l for l in state["lands"] if l["id"] == l_id), None)

        if not land: return False, "الصك غير موجود."

        amt = int(land.get("rent_pool", 0))

        if amt < 100: return False, "الإيجار المجمع ضئيل حالياً، انتظر قليلاً."

        land["rent_pool"] = 0

        state["cash"] += amt

        log_msg(f"تحصيل إيجارات بقيمة +{amt:,} عملة من صك #{land['id']}.")

        return True, f"تم استلام {amt:,} عملة كاش أرباح صافية!"



    if t == "commit_crime":

        c_id = d.get("crime")

        if c_id not in CRIMES: return False, "العملية غير صالحة."

        c = CRIMES[c_id]

        if random.random() < c["risk"]:

            fine = min(state["cash"], random.randint(6000, 22000))

            state["cash"] -= fine

            state["jail_until"] = now() + c["jail"]

            log_msg(f"🚨 داهمتك الشرطة أثناء [{c['name']}]! غرامة {fine:,} وسجن.")

            return False, f"🚔 حاصرتك المباحث! تم إيداعك السجن لـ {c['jail']} ثانية ومصادرة {fine:,} عملة."

        else:

            loot = random.randint(c["reward"][0], c["reward"][1])

            state["cash"] += loot

            log_msg(f"💰 نجاح عملية [{c['name']}] وحصد غنيمة +{loot:,} عملة!")

            return True, f"هروب نظيف بدون أي أثر! كسبت {loot:,} كاش في جيبك."



    if t == "mine_upgrade":

        try: m_id = int(d.get("id"))

        except Exception: return False, "رقم المنجم خاطئ."

        mine = next((m for m in state["mines"] if m["id"] == m_id), None)

        if not mine: return False, "المنجم غير موجود."

        s = MINE_SPECS[mine["kind"]]

        up = d.get("up")

        if up == "machine":

            if state["cash"] < s["m_cost"]: return False, "السيولة لا تكفي لشراء الحفارة."

            state["cash"] -= s["m_cost"]; mine["machines"] += 1

            return True, "تم تشغيل رأس حفر إضافي بالمنجم!"

        elif up == "workers":

            if state["cash"] < s["w_cost"]: return False, "السيولة لا تكفي لعقود العمال."

            state["cash"] -= s["w_cost"]; mine["workers"] += 4

            return True, "تم توظيف طاقم تعدين جديد!"

        elif up == "sell_ore":

            st = mine["stock"]

            if st < 1: return False, "مستودع الخام فارغ حالياً."

            p = state["prices"][mine["kind"]]

            tot = int(st * p)

            mine["stock"] = 0

            state["cash"] += tot

            log_msg(f"تصدير خام المنجم #{mine['id']} بالبورصة مقابل {tot:,} عملة.")

            return True, f"تم بيع الخام بالكامل وجنيت {tot:,} عملة كاش!"



    if t == "trade_stock":

        a_id, side = d.get("asset"), d.get("side")

        try: qty = int(d.get("qty", 1))

        except Exception: return False, "الكمية غير صحيحة."

        if qty <= 0 or a_id not in ASSETS: return False, "بيانات الصفقة غير صالحة."

        p = state["prices"][a_id]

        tot = int(p * qty)

        if side == "buy":

            if state["cash"] < tot: return False, f"تحتاج {tot:,} عملة لتنفيذ أمر الشراء."

            state["cash"] -= tot

            state["holdings"][a_id] = state["holdings"].get(a_id, 0) + qty

            log_msg(f"شراء {qty} من {ASSETS[a_id]['name']} بقيمة {tot:,}.")

            return True, "تم تنفيذ الصفقة بالبورصة فوراً."

        else:

            if state["holdings"].get(a_id, 0) < qty: return False, "لا تملك هذه الكمية للبيع."

            state["holdings"][a_id] -= qty

            state["cash"] += tot

            log_msg(f"بيع {qty} من {ASSETS[a_id]['name']} بقيمة {tot:,}.")

            return True, "تم البيع وإيداع العائد في سيولتك."



    return False, "إجراء غير معروف."



class Handler(BaseHTTPRequestHandler):

    def reply(self, status, content, c_type="application/json"):

        b = content.encode("utf-8")

        self.send_response(status)

        self.send_header("Content-Type", c_type + "; charset=utf-8")

        self.send_header("Content-Length", str(len(b)))

        self.send_header("Cache-Control", "no-store")

        self.end_headers()

        self.wfile.write(b)



    def do_GET(self):

        path = urlparse(self.path).path

        if path in ["/", "/index.html"]:

            cfg_data = json.dumps({

                "districts": DISTRICTS, "buildings": BUILDINGS,

                "mines": MINE_SPECS, "assets": ASSETS, "crimes": CRIMES,

                "grid_slots": GRID_SLOTS

            }, ensure_ascii=False)

            page = HTML.replace("__ROGN_CFG__", cfg_data)

            self.reply(200, page, "text/html")

            return

        elif path == "/api/state":

            with LOCK:

                run_simulation()

                save_state()

                d = json.dumps({"ok": True, "state": state, "now": now()}, ensure_ascii=False)

            self.reply(200, d)

            return

        self.reply(404, "Not Found", "text/plain")



    def do_POST(self):

        if urlparse(self.path).path == "/api/act":

            try:

                length = int(self.headers.get("Content-Length", 0))

                payload = json.loads(self.rfile.read(length).decode("utf-8"))

            except Exception:

                self.reply(400, json.dumps({"ok": False, "msg": "بيانات غير صالحة"}))

                return

            with LOCK:

                run_simulation()

                ok, msg = execute_action(payload)

                save_state()

                d = json.dumps({"ok": ok, "msg": msg, "state": state, "now": now()}, ensure_ascii=False)

            self.reply(200, d)

            return

        self.reply(404, "Not Found", "text/plain")



    def log_message(self, format, *args): pass



HTML = r'''<!DOCTYPE html>

<html lang="ar" dir="rtl">

<head>

<meta charset="utf-8">

<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">

<title>RØGN — إمبراطورية الأراضي والاستثمار 3D</title>

<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800;900&display=swap" rel="stylesheet">

<!-- محرك الرسوميات ثلاثي الأبعاد المعتمد عالمياً -->

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>

<style>

:root{

  --bg:#05080c;--card:rgba(13,22,30,0.88);--border:rgba(226,196,126,0.22);

  --gold:#e2c47e;--gold2:#fde047;--green:#10b981;--red:#f43f5e;--cyan:#06b6d4;--text:#f8fafc;

}

*{box-sizing:border-box}

body{margin:0;font-family:Tajawal,sans-serif;background:var(--bg);color:var(--text);overflow-x:hidden;-webkit-tap-highlight-color:transparent}

button,input,select{font-family:inherit}

button{cursor:pointer;border:none;transition:0.16s}

button:active{transform:scale(0.95)}



/* Top HUD */

.hud-top{position:fixed;top:0;left:0;right:0;z-index:50;background:linear-gradient(180deg,rgba(5,8,12,0.95),rgba(5,8,12,0.5),transparent);padding:12px 18px;display:flex;justify-content:space-between;align-items:center;pointer-events:none}

.hud-top *{pointer-events:auto}

.brand{display:flex;align-items:center;gap:12px}

.emblem{width:44px;height:44px;border-radius:12px;background:linear-gradient(135deg,#fde047,#b45309);color:#0f172a;display:grid;place-items:center;font-size:24px;font-weight:900;box-shadow:0 0 25px rgba(253,224,71,0.35)}

.brand h1{margin:0;font-size:20px;letter-spacing:1px}

.brand small{color:var(--gold);font-size:10px;font-weight:700}

.stats-bar{display:flex;gap:8px}

.stat-box{background:rgba(13,22,30,0.8);backdrop-filter:blur(12px);border:1px solid var(--border);border-radius:12px;padding:6px 12px;font-size:11px}

.stat-box b{color:var(--gold2);display:block;font-size:15px;font-weight:900}



/* 3D Viewport */

#canvasContainer{position:fixed;top:0;left:0;width:100vw;height:52vh;z-index:1;background:#020508}

.canvas-ctrls{position:absolute;bottom:14px;left:18px;z-index:10;display:flex;gap:6px}

.ctrl-btn{background:rgba(13,22,30,0.85);backdrop-filter:blur(8px);border:1px solid var(--border);color:#fff;border-radius:8px;padding:6px 12px;font-size:12px;font-weight:700}



/* Game Drawer */

.game-scroll{position:relative;z-index:20;margin-top:50vh;background:linear-gradient(180deg,rgba(5,8,12,0.97) 0%,var(--bg) 100px);border-top:1px solid var(--border);border-radius:24px 24px 0 0;min-height:52vh;padding:18px 16px 90px;box-shadow:0 -15px 40px rgba(0,0,0,0.85)}



/* Navigation Tabs */

.tabs-bar{display:flex;gap:8px;overflow-x:auto;padding-bottom:12px;scrollbar-width:none}

.tab-btn{background:rgba(255,255,255,0.03);color:#94a3b8;border:1px solid rgba(255,255,255,0.08);border-radius:12px;padding:10px 16px;font-size:13px;font-weight:800;white-space:nowrap}

.tab-btn.active{background:linear-gradient(135deg,rgba(253,224,71,0.22),rgba(253,224,71,0.06));color:var(--gold2);border-color:var(--gold)}



/* Cards & Grid */

.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px;margin-top:14px}

.card{background:var(--card);backdrop-filter:blur(16px);border:1px solid var(--border);border-radius:18px;padding:18px;position:relative}

.badge{padding:4px 8px;border-radius:20px;font-size:11px;font-weight:800;background:rgba(16,185,129,0.15);color:var(--green)}

.badge.gold{background:rgba(253,224,71,0.15);color:var(--gold2)}

.badge.red{background:rgba(244,63,94,0.15);color:var(--red)}

.btn{background:#1e293b;color:#fff;border:1px solid var(--border);border-radius:12px;padding:12px 18px;font-weight:800;font-size:13px}

.btn.gold{background:linear-gradient(135deg,#fde047,#b45309);color:#0f172a;border:none;box-shadow:0 4px 20px rgba(253,224,71,0.28)}

.btn.green{background:rgba(16,185,129,0.2);color:var(--green);border-color:rgba(16,185,129,0.35)}

.btn.red{background:rgba(244,63,94,0.2);color:var(--red);border-color:rgba(244,63,94,0.35)}

.btn.small{padding:8px 12px;font-size:12px}

.input{width:100%;background:#020508;border:1px solid var(--border);border-radius:10px;padding:12px;color:#fff;margin:8px 0;font-size:14px;outline:none}



/* Police Alert */

.jail-alert{background:linear-gradient(90deg,#4c0519,#881337);border:2px solid var(--red);border-radius:18px;padding:16px;margin-bottom:16px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 0 30px rgba(244,63,94,0.35)}



/* Toast Notification */

.toast{position:fixed;bottom:25px;left:50%;transform:translate(-50%,120px);z-index:200;background:#fde047;color:#0f172a;padding:12px 24px;border-radius:14px;font-weight:900;font-size:14px;transition:0.24s cubic-bezier(0.18, 0.89, 0.32, 1.28);box-shadow:0 15px 40px rgba(0,0,0,0.8);text-align:center;max-width:90%}

.toast.show{transform:translate(-50%,0)}.toast.bad{background:#f43f5e;color:#fff}

</style>

</head>

<body>



<div class="hud-top">

  <div class="brand">

    <div class="emblem">R</div>

    <div><h1>RØGN 3D</h1><small>مدينة المال والتطوير العقاري</small></div>

  </div>

  <div class="stats-bar">

    <div class="stat-box"><span style="color:#94a3b8">كاش:</span> <b id="cashDisplay">0</b></div>

    <div class="stat-box"><span style="color:#94a3b8">البنك:</span> <b id="bankDisplay">0</b></div>

  </div>

</div>



<div id="canvasContainer">

  <div class="canvas-ctrls">

    <button class="ctrl-btn" onclick="zoomCam(1.2)">🔍 +</button>

    <button class="ctrl-btn" onclick="zoomCam(0.8)">🔍 -</button>

    <button class="ctrl-btn" onclick="rotateCity()">🔄 تدوير</button>

  </div>

</div>



<div class="game-scroll">

  <div class="tabs-bar">

    <button class="tab-btn active" onclick="switchTab('city')">🏛️ أراضي وعقارات 3D</button>

    <button class="tab-btn" onclick="switchTab('mining')">⛏️ المناجم والموارد</button>

    <button class="tab-btn" onclick="switchTab('stocks')">📈 البورصة والأسواق</button>

    <button class="tab-btn" onclick="switchTab('finance')">💳 البنك والقروض</button>

    <button class="tab-btn" onclick="switchTab('blackmarket')">🔫 العمليات والسرقة</button>

  </div>



  <div id="tabContent"></div>

</div>



<div class="toast" id="toast"></div>



<script>

const CFG = __ROGN_CFG__;

let S = null;

let curTab = 'city';



// محرك الصوت التوليدي (Web Audio API)

let actx = null;

function playSound(type){

  try{

    if(!actx) actx = new (window.AudioContext || window.webkitAudioContext)();

    if(actx.state === 'suspended') actx.resume();

    const osc = actx.createOscillator();

    const gain = actx.createGain();

    osc.connect(gain); gain.connect(actx.destination);

    const now = actx.currentTime;

    if(type === 'cash'){

      osc.frequency.setValueAtTime(600, now);

      osc.frequency.exponentialRampToValueAtTime(1250, now + 0.15);

      gain.gain.setValueAtTime(0.25, now);

      gain.gain.exponentialRampToValueAtTime(0.01, now + 0.22);

      osc.start(now); osc.stop(now + 0.22);

    } else if(type === 'build'){

      osc.frequency.setValueAtTime(140, now);

      osc.frequency.linearRampToValueAtTime(280, now + 0.25);

      gain.gain.setValueAtTime(0.35, now);

      gain.gain.linearRampToValueAtTime(0.01, now + 0.3);

      osc.start(now); osc.stop(now + 0.3);

    }

  }catch(e){}

}



// ==========================================

// 🚀 محرك THREE.JS ثلاثي الأبعاد للمدينة

// ==========================================

let scene, camera, renderer, cityGroup;

let isDragging = false, prevMouseX = 0;

let camZoom = 11;



function init3D(){

  const container = document.getElementById('canvasContainer');

  scene = new THREE.Scene();

  scene.background = new THREE.Color(0x05080c);

  scene.fog = new THREE.FogExp2(0x05080c, 0.04);



  const aspect = container.clientWidth / container.clientHeight;

  camera = new THREE.OrthographicCamera(-camZoom*aspect, camZoom*aspect, camZoom, -camZoom, 0.1, 1000);

  camera.position.set(16, 20, 16);

  camera.lookAt(0, 0, 0);



  renderer = new THREE.WebGLRenderer({antialias: true});

  renderer.setSize(container.clientWidth, container.clientHeight);

  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

  container.appendChild(renderer.domElement);



  const hemiLight = new THREE.HemisphereLight(0xffffff, 0x1e293b, 0.85);

  scene.add(hemiLight);



  const dirLight = new THREE.DirectionalLight(0xfde047, 1.25);

  dirLight.position.set(12, 22, 10);

  scene.add(dirLight);



  cityGroup = new THREE.Group();

  scene.add(cityGroup);



  // شبكة الشوارع الأساسية

  const grid = new THREE.GridHelper(16, 8, 0xe2c47e, 0x1e293b);

  grid.position.y = -0.05;

  cityGroup.add(grid);



  // أدوات اللمس بالماوس والشاشة

  container.addEventListener('pointerdown', (e) => { isDragging = true; prevMouseX = e.clientX; });

  window.addEventListener('pointerup', () => isDragging = false);

  window.addEventListener('pointermove', (e) => {

    if(!isDragging) return;

    const deltaX = e.clientX - prevMouseX;

    cityGroup.rotation.y += deltaX * 0.008;

    prevMouseX = e.clientX;

  });



  animate();

}



function zoomCam(factor){

  camZoom = Math.max(6, Math.min(20, camZoom * factor));

  const container = document.getElementById('canvasContainer');

  const aspect = container.clientWidth / container.clientHeight;

  camera.left = -camZoom*aspect; camera.right = camZoom*aspect;

  camera.top = camZoom; camera.bottom = -camZoom;

  camera.updateProjectionMatrix();

}



function rotateCity(){

  if(cityGroup) cityGroup.rotation.y += Math.PI / 4;

}



function update3DCity(){

  if(!cityGroup || !S) return;



  // تنظيف الأبنية السابقة

  while(cityGroup.children.length > 1){

    cityGroup.remove(cityGroup.children[cityGroup.children.length - 1]);

  }



  // تجسيد كل صك أرض وبناء في الـ 3D

  S.lands.forEach(l => {

    const slotIdx = l.grid_idx % CFG.grid_slots.length;

    const coords = CFG.grid_slots[slotIdx];

    const plot = new THREE.Group();

    plot.position.set(coords[0] * 3.8, 0, coords[1] * 3.8);



    // بلاطة الأرضية

    const baseGeo = new THREE.BoxGeometry(3.0, 0.18, 3.0);

    const baseMat = new THREE.MeshStandardMaterial({

      color: l.building ? 0x1e293b : 0x0f172a,

      roughness: 0.5, metalness: 0.3

    });

    plot.add(new THREE.Mesh(baseGeo, baseMat));



    // إذا تم تشييد عقار، ترتفع تفاصيله

    if(l.building){

      const b = CFG.buildings[l.building];

      let h = 1.0, color = 0x38bdf8;

      if(b.tier === 2){ h = 2.4; color = 0x818cf8; }

      else if(b.tier === 3){ h = 3.8; color = 0xf59e0b; }

      else if(b.tier === 4){ h = 6.2; color = 0x10b981; }



      // الهيكل الرئيسي للبرج

      const bGeo = new THREE.BoxGeometry(2.2, h, 2.2);

      const bMat = new THREE.MeshStandardMaterial({color: color, roughness: 0.25, metalness: 0.85});

      const bMesh = new THREE.Mesh(bGeo, bMat);

      bMesh.position.y = h / 2;

      plot.add(bMesh);



      // لمبة الملاحة الجوية الحمراء فوق القمة

      const beaconGeo = new THREE.SphereGeometry(0.18, 8, 8);

      const beaconMat = new THREE.MeshBasicMaterial({color: 0xf43f5e});

      const beacon = new THREE.Mesh(beaconGeo, beaconMat);

      beacon.position.y = h + 0.15;

      plot.add(beacon);

    }



    cityGroup.add(plot);

  });

}



function animate(){

  requestAnimationFrame(animate);

  if(cityGroup && !isDragging){

    cityGroup.rotation.y += 0.001;

  }

  renderer.render(scene, camera);

}



window.addEventListener('resize', () => {

  const container = document.getElementById('canvasContainer');

  if(!container || !camera || !renderer) return;

  const aspect = container.clientWidth / container.clientHeight;

  camera.left = -camZoom*aspect; camera.right = camZoom*aspect;

  camera.top = camZoom; camera.bottom = -camZoom;

  camera.updateProjectionMatrix();

  renderer.setSize(container.clientWidth, container.clientHeight);

});



// ==========================================

// 🕹️ محرك أسلوب اللعب ومزامنة الخادم

// ==========================================

function fmt(n){ return Number(n||0).toLocaleString('en-US'); }



function toast(msg, bad=false){

  const t = document.getElementById('toast');

  t.innerText = msg;

  t.className = 'toast show' + (bad ? ' bad' : '');

  clearTimeout(t.timer);

  t.timer = setTimeout(() => t.className = 'toast', 2800);

}



async function act(payload){

  try{

    const res = await fetch('/api/act', {

      method: 'POST',

      headers: {'Content-Type': 'application/json'},

      body: JSON.stringify(payload)

    });

    const d = await res.json();

    if(d.state){ S = d.state; update3DCity(); }

    render();

    toast(d.msg, !d.ok);

    if(d.ok){

      if(payload.type.includes('build')) playSound('build');

      else playSound('cash');

    }

  }catch(e){ toast('تعذر الاتصال بالسيرفر!', true); }

}



async function fetchState(){

  try{

    const res = await fetch('/api/state');

    const d = await res.json();

    S = d.state;

    update3DCity();

    render();

  }catch(e){}

}



function switchTab(t){

  curTab = t;

  document.querySelectorAll('.tab-btn').forEach(b => {

    b.classList.toggle('active', b.getAttribute('onclick').includes(t));

  });

  render();

}



function render(){

  if(!S) return;

  document.getElementById('cashDisplay').innerText = fmt(S.cash) + ' $';

  document.getElementById('bankDisplay').innerText = fmt(S.bank) + ' $';



  const view = document.getElementById('tabContent');

  let html = '';



  const jailSeconds = Math.max(0, Math.ceil(S.jail_until - Date.now()/1000));

  if(jailSeconds > 0){

    html += `

    <div class="jail-alert">

      <div>

        <b style="font-size:16px">🚔 أنت قيد الاحتجاز لدى المباحث الجنائية!</b>

        <div style="font-size:12px;color:#fecdd3;margin-top:3px">متبقي على المحكومية: <b>${jailSeconds} ثانية</b>. جميع أملاكك معلقة.</div>

      </div>

      <button class="btn gold" onclick="act({type:'bail'})">سداد الكفالة (40,000 $)</button>

    </div>`;

  }



  if(curTab === 'city') html += renderCityTab();

  if(curTab === 'mining') html += renderMiningTab();

  if(curTab === 'stocks') html += renderStocksTab();

  if(curTab === 'finance') html += renderFinanceTab();

  if(curTab === 'blackmarket') html += renderCrimeTab();



  view.innerHTML = html;

}



function renderCityTab(){

  let lands = S.lands.map(l => {

    const dist = CFG.districts[l.district];

    const b = l.building ? CFG.buildings[l.building] : null;

    return `

    <div class="card">

      <div style="display:flex;justify-content:space-between">

        <div><span class="badge gold">${dist.name}</span><h3 style="margin:8px 0 3px">صك عقار #${l.id}</h3></div>

        <span class="badge">${b ? 'مشروع مشيد 3D' : 'أرض فضاء'}</span>

      </div>

      <p style="color:#94a3b8;font-size:12px">${b ? b.name + ' — ' + b.desc : 'صك أرض جاهز للبناء والتجسيد في المشهد ثلاثي الأبعاد.'}</p>

      ${b ? `

        <div style="background:#020508;padding:12px;border-radius:12px;margin:12px 0;border:1px solid rgba(16,185,129,0.25)">

          <div style="font-size:11px;color:#94a3b8">أرباح الإيجار المجمعة بخزنة البرج:</div>

          <b style="color:var(--green);font-size:22px">${fmt(Math.floor(l.rent_pool))} $</b>

          <div style="font-size:11px;color:#94a3b8;margin-top:3px">التدفق: ${fmt(b.rent)} $ / دقيقة</div>

        </div>

        <button class="btn green" style="width:100%" onclick="act({type:'collect_rent', land_id:${l.id}})">💰 سحب الإيجارات كاش</button>

      ` : `

        <div style="margin-top:10px">

          <select class="input" id="bldg-${l.id}">

            ${Object.keys(CFG.buildings).map(k => `

              <option value="${k}">${CFG.buildings[k].name} (التكلفة: ${fmt(CFG.buildings[k].cost)} $)</option>

            `).join('')}

          </select>

          <button class="btn gold" style="width:100%" onclick="act({type:'build_property', land_id:${l.id}, building:document.getElementById('bldg-${l.id}').value})">🏗️ بناء وتجسيد في الـ 3D</button>

        </div>

      `}

    </div>`;

  }).join('');



  return `

  <div style="display:flex;justify-content:space-between;align-items:center">

    <div><h2>🏛️ صكوك الأراضي والعقارات 3D</h2><p style="color:#94a3b8;margin:0;font-size:12px">الأبنية ترتفع فورياً في الخريطة ثلاثية الأبعاد بالأعلى.</p></div>

    <span class="badge gold">${S.lands.length} صوك نشطة</span>

  </div>

  <div class="grid">${lands}</div>



  <h3 style="margin:26px 0 10px">🛒 شراء صكوك أراضٍ جديدة بالعاصمة</h3>

  <div class="grid">

    ${Object.keys(CFG.districts).map(k => `

      <div class="card">

        <h3>${CFG.districts[k].name}</h3>

        <div style="font-size:22px;color:var(--gold2);font-weight:900;margin:10px 0">${fmt(CFG.districts[k].land_price)} $</div>

        <button class="btn gold" style="width:100%" onclick="act({type:'buy_land', district:'${k}'})">شراء الصك وحجز الموقع</button>

      </div>

    `).join('')}

  </div>`;

}



function renderMiningTab(){

  return `

  <h2>⛏️ المناجم وخطوط استخراج المعادن</h2>

  <div class="grid">

    ${S.mines.map(m => {

      const s = CFG.mines[m.kind];

      return `

      <div class="card">

        <h3>⛏️ ${s.name} #${m.id}</h3>

        <div style="background:#020508;padding:12px;border-radius:12px;margin:10px 0">

          <div style="font-size:12px;display:flex;justify-content:space-between">

            <span>الخام بالمستودع:</span>

            <b>${fmt(Math.floor(m.stock))} / ${fmt(s.cap)} طن</b>

          </div>

          <div style="font-size:11px;color:#94a3b8;margin-top:5px">الحفارات: ${m.machines} | طاقم التعدين: ${m.workers}</div>

        </div>

        <div style="display:flex;gap:6px">

          <button class="btn green small" style="flex:1" onclick="act({type:'mine_upgrade', id:${m.id}, up:'sell_ore'})">بيع الخام كاش</button>

          <button class="btn small" onclick="act({type:'mine_upgrade', id:${m.id}, up:'machine'})">+حفارة</button>

          <button class="btn small" onclick="act({type:'mine_upgrade', id:${m.id}, up:'workers'})">+عمال</button>

        </div>

      </div>`;

    }).join('')}

  </div>`;

}



function renderStocksTab(){

  return `

  <h2>📈 شاشة التداول والأسهم المركزية</h2>

  <div class="grid">

    ${Object.keys(CFG.assets).map(k => `

      <div class="card">

        <div style="display:flex;justify-content:space-between">

          <div><h3 style="margin:0">${CFG.assets[k].name}</h3><small style="color:var(--gold)">${CFG.assets[k].symbol}</small></div>

          <div style="font-size:24px;font-weight:900;color:var(--gold2)">${fmt(S.prices[k])} $</div>

        </div>

        <div style="font-size:12px;color:#94a3b8;margin:12px 0">محفظتك تملك: <b>${fmt(S.holdings[k]||0)} حصة</b></div>

        <div style="display:flex;gap:8px">

          <input class="input" style="margin:0;width:90px" type="number" value="1" id="stk-${k}">

          <button class="btn gold" style="flex:1" onclick="act({type:'trade_stock', asset:'${k}', side:'buy', qty:document.getElementById('stk-${k}').value})">شراء</button>

          <button class="btn" style="flex:1" onclick="act({type:'trade_stock', asset:'${k}', side:'sell', qty:document.getElementById('stk-${k}').value})">بيع</button>

        </div>

      </div>

    `).join('')}

  </div>`;

}



function renderFinanceTab(){

  return `

  <h2>💳 الخزينة والتمويلات المصرفية</h2>

  <div class="grid">

    <div class="card">

      <h3>🏦 الخزينة: إيداع وسحب</h3>

      <input class="input" type="number" id="bankAmt" placeholder="أدخل المبلغ...">

      <div style="display:flex;gap:8px;margin-top:10px">

        <button class="btn gold" style="flex:1" onclick="act({type:'bank_op', mode:'in', amt:document.getElementById('bankAmt').value})">إيداع بالخزينة</button>

        <button class="btn" style="flex:1" onclick="act({type:'bank_op', mode:'out', amt:document.getElementById('bankAmt').value})">سحب كاش</button>

      </div>

    </div>

    <div class="card">

      <h3>📋 القروض والتسهيلات</h3>

      ${S.loan > 0 ? `

        <div style="background:#4c0519;padding:14px;border-radius:12px;margin-bottom:12px;border:1px solid var(--red)">

          <div style="font-size:12px;color:#fecdd3">الدين القائم الواجب سداده:</div>

          <b style="font-size:24px">${fmt(S.loan)} $</b>

        </div>

        <button class="btn green" style="width:100%" onclick="act({type:'pay_loan'})">سداد الدين بالكامل</button>

      ` : `

        <div style="display:flex;flex-direction:column;gap:8px">

          <button class="btn" onclick="act({type:'take_loan', amt:150000})">قرض تأسيسي (150,000 $)</button>

          <button class="btn gold" onclick="act({type:'take_loan', amt:500000})">تمويل عقاري (500,000 $)</button>

        </div>

      `}

    </div>

  </div>`;

}



function renderCrimeTab(){

  return `

  <h2>🔫 العمليات الخاصة والسوق السوداء</h2>

  <div class="grid">

    ${Object.keys(CFG.crimes).map(k => `

      <div class="card">

        <h3>${CFG.crimes[k].name}</h3>

        <div style="font-size:12px;color:var(--gold2);margin:10px 0">

          الغنيمة: <b>${fmt(CFG.crimes[k].reward[0])} - ${fmt(CFG.crimes[k].reward[1])} $</b><br>

          مستوى الخطر: <b style="color:var(--red)">${Math.round(CFG.crimes[k].risk * 100)}%</b>

        </div>

        <button class="btn red" style="width:100%" onclick="act({type:'commit_crime', crime:'${k}'})">تنفيذ السطو الآن</button>

      </div>

    `).join('')}

  </div>`;

}



window.addEventListener('DOMContentLoaded', () => {

  init3D();

  fetchState();

  setInterval(fetchState, 3500);

});

</script>

</body>

</html>'''



if __name__ == "__main__":

    server = Server(("0.0.0.0", PORT), Handler)

    print(f"RØGN 3D Studio Engine Launched on Port {PORT}")

    try:

        server.serve_forever()

    except KeyboardInterrupt: pass

    finally: server.server_close()