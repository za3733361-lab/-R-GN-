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
SAVE_FILE = os.path.join(BASE_DIR, "rogn_save.json")
LOCK = threading.RLock()

# أسواق المال والسلع
ASSETS = {
    "gold":   {"name": "سبائك الذهب", "symbol": "XAU", "type": "metal", "base": 3400, "vol": 0.009, "dec": 0},
    "copper": {"name": "خام النحاس",  "symbol": "CU",  "type": "metal", "base": 68,   "vol": 0.013, "dec": 1},
    "iron":   {"name": "خام الحديد",   "symbol": "FE",  "type": "metal", "base": 45,   "vol": 0.011, "dec": 1},
    "tech":   {"name": "سهم تقنية RØGN", "symbol": "TCX", "type": "stock", "base": 510,  "vol": 0.020, "dec": 2},
    "energy": {"name": "سهم الطاقة والصناعة", "symbol": "NRG", "type": "stock", "base": 310,  "vol": 0.015, "dec": 2}
}

DISTRICTS = {
    "d1": {"name": "مخطط الرمال", "desc": "حي حيوي ناشئ، رخيص التكلفة ومثالي لبناء الوحدات السكنية الأولى.", "land_price": 50000, "max_slots": 6},
    "d2": {"name": "داون تاون العاصمة", "desc": "مركز الأعمال والشركات، كثافة عالية ومناسب للمعارض التجارية والعماير.", "land_price": 280000, "max_slots": 4},
    "d3": {"name": "الواجهة البحرية الملكية", "desc": "أفخم أراضي الساحل، مخصصة للأبراج الشاهقة والفنادق الاستثمارية.", "land_price": 1200000, "max_slots": 3}
}

BUILDINGS = {
    "house":     {"name": "فيلا سكنية",      "cost": 35000,   "rent": 1400,  "districts": ["d1", "d2"], "desc": "إيجار دوري مستقر ومستأجرين دائمين."},
    "apartment": {"name": "عمارة استثمارية",  "cost": 160000,  "rent": 6800,  "districts": ["d1", "d2"], "desc": "شقق مفروشة بعائد نقدي ممتاز."},
    "mall":      {"name": "مجمع تجاري",     "cost": 550000,  "rent": 24000, "districts": ["d2", "d3"], "desc": "معارض ومطاعم تولد تدفقاً مالياً ضخماً."},
    "tower":     {"name": "برج RØGN الإداري", "cost": 2500000, "rent": 115000,"districts": ["d3"],       "desc": "ناطحة سحاب استثمارية تدر أرباحاً هائلة."}
}

FACTORIES = {
    "smelter": {"name": "مجمع صهر الحديد", "cost": 220000, "input": "iron", "output": "steel", "rate": 25, "desc": "يحول خام الحديد إلى قضبان تسليح صلبة."},
    "cables":  {"name": "مصنع كابلات النحاس", "cost": 380000, "input": "copper", "output": "wire", "rate": 18, "desc": "تصنيع أسلاك وكابلات كهربائية صناعية."},
    "chips":   {"name": "مختبر معالجات الذهب", "cost": 1600000, "input": "gold", "output": "microchip", "rate": 3, "desc": "تقنية دقيقة تحول سبائك الذهب لرقائق ذكاء اصطناعي."}
}

PRODUCTS = {
    "steel":     {"name": "حديد تسليح مقوّى", "price": 120},
    "wire":      {"name": "كابلات طاقة فائقة", "price": 210},
    "microchip": {"name": "رقاقات حوسبة خارقة", "price": 11500}
}

MINE_SPECS = {
    "copper": {"name": "منجم النحاس", "res": "copper", "cost": 120000, "rate": 28, "crew": 4, "cap": 2500, "m_cost": 45000, "w_cost": 16000},
    "iron":   {"name": "منجم الحديد",  "res": "iron",   "cost": 240000, "rate": 45, "crew": 5, "cap": 3500, "m_cost": 65000, "w_cost": 22000},
    "gold":   {"name": "منجم الذهب",   "res": "gold",   "cost": 950000, "rate": 1.8, "crew": 5, "cap": 250,  "m_cost": 280000, "w_cost": 85000}
}

CRIMES = {
    "pocket": {"name": "نشل حقائب في السوق", "reward": (1200, 4000), "risk": 0.22, "jail": 25, "desc": "عملية خفيفة وسريعة بين الزحام."},
    "store":  {"name": "اقتحام متجر إلكترونيات", "reward": (15000, 38000), "risk": 0.42, "jail": 60, "desc": "سطو في منتصف الليل على خزنة المتجر."},
    "bank":   {"name": "تفجير خزنة البنك المركزي", "reward": (90000, 320000), "risk": 0.70, "jail": 120, "desc": "عملية هوليوودية عالية الخطورة وثروة طائلة."}
}

def now():
    return time.time()

def initial_state():
    prices, hist = {}, {}
    for k, v in ASSETS.items():
        prices[k] = v["base"]
        hist[k] = [v["base"]] * 30

    return {
        "cash": 200000,
        "bank": 250000,
        "loan": 0,
        "jail_until": 0,
        "shield_until": 0,
        "holdings": {k: 0 for k in ASSETS},
        "inventory": {k: 0 for k in PRODUCTS},
        "prices": prices,
        "history": hist,
        "last_market": now(),
        "market_open": True,
        "lands": [
            {"id": 1, "district": "d1", "building": "house", "rent_pool": 0, "last_rent": now()}
        ],
        "mines": [
            {"id": 1, "kind": "copper", "stock": 150.0, "cap": 2500, "machines": 1, "workers": 4, "last": now()}
        ],
        "factories": [],
        "logs": [
            [time.strftime("%H:%M"), "مرحباً بك في إمبراطورية RØGN الاقتصادية."],
            [time.strftime("%H:%M"), "تم تسليمك صك أرض وبناء سكني ومنجم نحاس لبدء أعمالك."]
        ],
        "news": [
            "طفرة عقارية تجتاح العاصمة والطلب على صكوك الأراضي يصل مستويات تاريخية.",
            "البنك المركزي يطرح حزم تمويل وقروض للمشاريع الصناعية الكبرى.",
            "الشرطة ترفع حالة التأهب لمكافحة عصابات السطو وسرقة الخزائن."
        ]
    }

def load_state():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if "lands" in data and "cash" in data:
                return data
        except Exception:
            pass
    return initial_state()

state = load_state()

def save_state():
    tmp = SAVE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False)
    os.replace(tmp, SAVE_FILE)

def log_event(text):
    state["logs"].insert(0, [time.strftime("%H:%M"), text])
    state["logs"] = state["logs"][:40]

def is_jailed():
    return now() < state.get("jail_until", 0)

def run_simulation():
    curr = now()
    
    # 1. إيجارات العقارات
    for l in state["lands"]:
        if l["building"] and l["building"] in BUILDINGS:
            b = BUILDINGS[l["building"]]
            elapsed = curr - l.get("last_rent", curr)
            earned = (b["rent"] / 60.0) * (elapsed / 2.0)
            l["rent_pool"] = round(l.get("rent_pool", 0) + earned, 1)
            l["last_rent"] = curr

    # 2. إنتاج المناجم
    for m in state["mines"]:
        s = MINE_SPECS[m["kind"]]
        needed = max(1, m["machines"] * s["crew"])
        labor = min(1.0, m["workers"] / needed)
        elapsed = curr - m.get("last", curr)
        rate_min = m["machines"] * s["rate"] * labor
        made = rate_min * (elapsed / 60.0)
        m["stock"] = min(float(m["cap"]), m["stock"] + made)
        m["last"] = curr

    # 3. خطوط المصانع
    for f in state.get("factories", []):
        spec = FACTORIES[f["kind"]]
        elapsed = curr - f.get("last", curr)
        if elapsed >= 8:
            batches = int(elapsed // 8)
            needed_ore = batches * 4
            m_src = next((m for m in state["mines"] if MINE_SPECS[m["kind"]]["res"] == spec["input"] and m["stock"] >= needed_ore), None)
            if m_src:
                m_src["stock"] -= needed_ore
                state["inventory"][spec["output"]] = state["inventory"].get(spec["output"], 0) + (batches * spec["rate"])
            f["last"] = curr

    # 4. نبض البورصة الحي
    if state["market_open"] and (curr - state.get("last_market", curr)) >= 3.5:
        for k, a in ASSETS.items():
            p = float(state["prices"][k])
            p *= 1 + (random.random() - 0.493) * a["vol"]
            p = max(a["base"] * 0.4, min(a["base"] * 2.8, p))
            state["prices"][k] = round(p, 2 if a["type"] == "stock" else 1)
            state["history"][k].append(p)
            state["history"][k] = state["history"][k][-35:]
        state["last_market"] = curr

def execute_action(d):
    t = d.get("type")

    if is_jailed() and t not in ["bail", "status"]:
        left = int(state["jail_until"] - now())
        return False, f"أنت بالسجن! متبقي: {left} ثانية أو ادفع الكفالة فوراً."

    if t == "bail":
        if not is_jailed(): return False, "أنت لست بالسجن."
        cost = 35000
        if state["cash"] < cost: return False, f"الكفالة {cost:,} عملة وسيولتك لا تكفي."
        state["cash"] -= cost
        state["jail_until"] = 0
        log_event(f"تم الإفراج عنك بعد سداد كفالة {cost:,} عملة.")
        return True, "خرجت من السجن بنجاح! احذر من الدوريات."

    if t == "bank_op":
        try: amt = int(d.get("amt", 0))
        except: return False, "المبلغ غير صحيح."
        if amt <= 0: return False, "أدخل مبلغاً صحيحاً."
        mode = d.get("mode")
        if mode == "in":
            if amt > state["cash"]: return False, "لا تملك هذا المبلغ باليد."
            state["cash"] -= amt
            state["bank"] += amt
            log_event(f"إيداع مصرفي: +{amt:,} عملة.")
            return True, "تم الإيداع بالبنك بنجاح."
        elif mode == "out":
            if amt > state["bank"]: return False, "رصيدك بالبنك غير كافٍ."
            state["bank"] -= amt
            state["cash"] += amt
            log_event(f"سحب نقدي: {amt:,} عملة.")
            return True, "تم سحب المبلغ إلى الكاش."

    if t == "take_loan":
        if state["loan"] > 0: return False, "لديك قرض سابق، سدده أولاً."
        try: amt = int(d.get("amt", 0))
        except: amt = 0
        if amt not in [100000, 300000, 1000000]: return False, "مبلغ القرض غير مطابق."
        repay = int(amt * 1.18)
        state["loan"] = repay
        state["cash"] += amt
        log_event(f"استلام تمويل بنكي بقيمة {amt:,} (السداد: {repay:,}).")
        return True, f"تم استلام القرض بنجاح! السداد المطلوب: {repay:,} عملة."

    if t == "pay_loan":
        if state["loan"] <= 0: return False, "ليس عليك أي ديون حالية."
        due = state["loan"]
        if state["cash"] < due: return False, f"تحتاج {due:,} عملة لسداد الدين كاملاً."
        state["cash"] -= due
        state["loan"] = 0
        log_event(f"سداد كامل القرض البنكي بقيمة {due:,} عملة.")
        return True, "تمت تصفية القرض وأصبح سجلك الائتماني ممتازاً!"

    if t == "commit_crime":
        c_id = d.get("crime")
        if c_id not in CRIMES: return False, "نوع العملية غير صالح."
        c = CRIMES[c_id]
        if random.random() < c["risk"]:
            fine = min(state["cash"], random.randint(4000, 18000))
            state["cash"] -= fine
            state["jail_until"] = now() + c["jail"]
            log_event(f"🚨 قبض عليك البوليس متلبساً بـ [{c['name']}]! غرامة {fine:,} وحكم سجن.")
            return False, f"🚔 صفارات الإنذار تحاصرك! أودعت السجن لـ {c['jail']} ثانية وغرامة {fine:,} عملة."
        else:
            loot = random.randint(c["reward"][0], c["reward"][1])
            state["cash"] += loot
            log_event(f"💰 نجاح عملية [{c['name']}] والغنيمة {loot:,} كاش!")
            return True, f"هروب أسطوري! كسبت {loot:,} عملة صافية في جيبك."

    if t == "buy_land":
        dist_id = d.get("district")
        if dist_id not in DISTRICTS: return False, "الحي غير متوفر."
        dist = DISTRICTS[dist_id]
        owned = len([l for l in state["lands"] if l["district"] == dist_id])
        if owned >= dist["max_slots"]: return False, "وصلت للحد الأقصى للتملك في هذا الحي."
        if state["cash"] < dist["land_price"]: return False, f"قيمة الأرض {dist['land_price']:,} عملة."
        state["cash"] -= dist["land_price"]
        new_id = max([l["id"] for l in state["lands"]] + [0]) + 1
        state["lands"].append({"id": new_id, "district": dist_id, "building": None, "rent_pool": 0, "last_rent": now()})
        log_event(f"شراء صك أرض استثمارية رقم #{new_id} في {dist['name']}.")
        return True, f"مبروك! صك الأرض ملكك الآن في {dist['name']}."

    if t == "build_property":
        try: l_id = int(d.get("land_id"))
        except: return False, "رقم الصك خاطئ."
        land = next((l for l in state["lands"] if l["id"] == l_id), None)
        if not land: return False, "الأرض غير موجودة."
        if land["building"]: return False, "الأرض عليها مبنى قائم بالفعل."
        b_kind = d.get("building")
        if b_kind not in BUILDINGS: return False, "نوع العقار غير معروف."
        b = BUILDINGS[b_kind]
        if land["district"] not in b["districts"]: return False, "مخطط البلدية لا يسمح بهذا البناء هنا."
        if state["cash"] < b["cost"]: return False, f"تكلفة التشييد {b['cost']:,} عملة."
        state["cash"] -= b["cost"]
        land["building"] = b_kind
        land["last_rent"] = now()
        land["rent_pool"] = 0
        log_event(f"تشييد [{b['name']}] على الأرض صك #{land['id']}.")
        return True, f"تم اكتمال البناء وتدشين عقارك بنجاح!"

    if t == "collect_rent":
        try: l_id = int(d.get("land_id"))
        except: return False, "رقم الأرض غير صحيح."
        land = next((l for l in state["lands"] if l["id"] == l_id), None)
        if not land: return False, "الأرض غير متوفرة."
        amt = int(land.get("rent_pool", 0))
        if amt < 100: return False, "الإيجار المجمع قليل جداً حالياً."
        land["rent_pool"] = 0
        state["cash"] += amt
        log_event(f"تحصيل إيجارات بقيمة +{amt:,} عملة من صك #{land['id']}.")
        return True, f"تم تحصيل {amt:,} عملة وإيداعها في سيولتك!"

    if t == "buy_factory":
        f_kind = d.get("factory")
        if f_kind not in FACTORIES: return False, "المصنع غير مسجل."
        spec = FACTORIES[f_kind]
        if state["cash"] < spec["cost"]: return False, f"قيمة المصنع وتجهيزاته {spec['cost']:,} عملة."
        state["cash"] -= spec["cost"]
        new_id = max([f.get("id", 0) for f in state.get("factories", [])] + [0]) + 1
        state["factories"].append({"id": new_id, "kind": f_kind, "last": now()})
        log_event(f"تدشين مجمع صناعي جديد: [{spec['name']}].")
        return True, "تم افتتاح المصنع وبدء خطوط المعالجة الأوتوماتيكية!"

    if t == "sell_product":
        p_id = d.get("product")
        if p_id not in PRODUCTS: return False, "المنتج غير متوفر."
        cnt = state["inventory"].get(p_id, 0)
        if cnt <= 0: return False, "مخزون هذا المنتج فارغ حالياً."
        val = cnt * PRODUCTS[p_id]["price"]
        state["inventory"][p_id] = 0
        state["cash"] += val
        log_event(f"تصدير كامل إنتاج [{PRODUCTS[p_id]['name']}] بمبلغ {val:,} عملة.")
        return True, f"تم بيع الشحنة للأسواق العالمية وربحت {val:,} عملة كاش!"

    if t == "buy_mine":
        k = d.get("kind")
        if k not in MINE_SPECS: return False, "نوع المنجم خاطئ."
        s = MINE_SPECS[k]
        if state["cash"] < s["cost"]: return False, f"قيمة رخصة المنجم {s['cost']:,} عملة."
        state["cash"] -= s["cost"]
        new_id = max([m["id"] for m in state["mines"]] + [0]) + 1
        state["mines"].append({"id": new_id, "kind": k, "stock": 0, "cap": s["cap"], "machines": 1, "workers": s["crew"], "last": now()})
        log_event(f"امتلاك وتصريح حقل تنقيب [{s['name']}] جديد.")
        return True, "تم بدء أعمال الحفر والتنقيب رسمياً!"

    if t == "mine_upgrade":
        try: m_id = int(d.get("id"))
        except: return False, "رقم المنجم خاطئ."
        mine = next((m for m in state["mines"] if m["id"] == m_id), None)
        if not mine: return False, "المنجم غير موجود."
        s = MINE_SPECS[mine["kind"]]
        up = d.get("up")
        if up == "machine":
            if state["cash"] < s["m_cost"]: return False, "السيولة لا تكفي لشراء الحفارة."
            state["cash"] -= s["m_cost"]
            mine["machines"] += 1
            return True, "تم تشغيل حفارة هيدروليكية إضافية بالمنجم!"
        elif up == "workers":
            if state["cash"] < s["w_cost"]: return False, "السيولة لا تكفي لعقود العمالة."
            state["cash"] -= s["w_cost"]
            mine["workers"] += 4
            return True, "تم توظيف طاقم حفر تشغيلي جديد!"
        elif up == "sell_ore":
            st = mine["stock"]
            if st < 1: return False, "المخزون الخام فارغ."
            p = state["prices"][s["res"]]
            total = int(st * p)
            mine["stock"] = 0
            state["cash"] += total
            log_event(f"بيع خام المنجم #{mine['id']} بالبورصة بقيمة {total:,} عملة.")
            return True, f"تم تصريف الخام وحصلت على {total:,} عملة كاش!"

    if t == "trade_stock":
        a_id, side = d.get("asset"), d.get("side")
        try: qty = int(d.get("qty", 1))
        except: return False, "الكمية خاطئة."
        if qty <= 0 or a_id not in ASSETS: return False, "بيانات الصفقة غير سليمة."
        p = state["prices"][a_id]
        tot = int(p * qty)
        if side == "buy":
            if state["cash"] < tot: return False, f"تحتاج {tot:,} عملة لتنفيذ أمر الشراء."
            state["cash"] -= tot
            state["holdings"][a_id] = state["holdings"].get(a_id, 0) + qty
            log_event(f"شراء {qty} سهم/وحدة من {ASSETS[a_id]['name']} بقيمة {tot:,}.")
            return True, "تم تنفيذ الصفقة في البورصة فوراً."
        elif side == "sell":
            have = state["holdings"].get(a_id, 0)
            if qty > have: return False, "لا تملك هذه الكمية في محفظتك."
            state["holdings"][a_id] = have - qty
            state["cash"] += tot
            log_event(f"بيع {qty} سهم/وحدة من {ASSETS[a_id]['name']} بقيمة {tot:,}.")
            return True, "تم البيع وإيداع العوائد في سيولتك."

    return False, "أمر غير معروف."

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, content, c_type="application/json"):
        body = content.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", c_type + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path in ["/", "/index.html"]:
            cfg_data = json.dumps({
                "districts": DISTRICTS, "buildings": BUILDINGS,
                "mines": MINE_SPECS, "factories": FACTORIES,
                "products": PRODUCTS, "assets": ASSETS, "crimes": CRIMES
            }, ensure_ascii=False)
            page = HTML.replace("__GAME_CONFIG__", cfg_data)
            self.reply(200, page, "text/html")
            return
        elif path == "/api/state":
            with LOCK:
                run_simulation()
                save_state()
                data = json.dumps({"ok": True, "state": state, "now": now()}, ensure_ascii=False)
            self.reply(200, data)
            return
        self.reply(404, "Not Found", "text/plain")

    def do_POST(self):
        if urlparse(self.path).path == "/api/act":
            try:
                length = int(self.headers.get("Content-Length", 0))
                payload = json.loads(self.rfile.read(length).decode("utf-8"))
            except:
                self.reply(400, json.dumps({"ok": False, "msg": "خطأ في قراءة الطلب"}))
                return
            with LOCK:
                run_simulation()
                ok, msg = execute_action(payload)
                save_state()
                data = json.dumps({"ok": ok, "msg": msg, "state": state, "now": now()}, ensure_ascii=False)
            self.reply(200, data)
            return
        self.reply(404, "Not Found", "text/plain")

    def log_message(self, format, *args):
        pass

HTML = r'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
<title>RØGN — إمبراطورية المال والصناعة</title>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800;900&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#070d10;--card:#0f1a20;--card2:#14222a;--border:rgba(223,192,119,0.22);
  --gold:#e2c47e;--gold2:#f4de9e;--green:#2ec9a0;--red:#ef6d78;--text:#f5f4f0;--muted:#8c9ea6;
}
*{box-sizing:border-box}
body{margin:0;font-family:Tajawal,sans-serif;background:radial-gradient(circle at 85% 0%,rgba(46,201,160,0.15),transparent 40%),radial-gradient(circle at 10% 45%,rgba(226,196,126,0.08),transparent 35%),var(--bg);color:var(--text);min-height:100vh;padding-bottom:80px;overflow-x:hidden}
button,input,select{font-family:inherit}
button{cursor:pointer;transition:0.18s;border:none}
button:active{transform:scale(0.96)}

/* Navbar */
.topbar{position:sticky;top:0;z-index:25;background:rgba(7,13,16,0.88);backdrop-filter:blur(18px);border-bottom:1px solid var(--border);padding:12px 20px;display:flex;justify-content:space-between;align-items:center}
.logo{display:flex;align-items:center;gap:12px}
.mark{width:44px;height:44px;border-radius:12px;background:linear-gradient(135deg,#f4de9e,#aa8139);color:#12120e;display:grid;place-items:center;font-size:24px;font-weight:900;box-shadow:0 0 25px rgba(226,196,126,0.25)}
.logo h1{margin:0;font-size:22px;letter-spacing:1px}
.logo small{color:var(--gold);font-size:10px;display:block}
.stat-pill{display:flex;gap:10px}
.sp-box{background:rgba(255,255,255,0.03);border:1px solid var(--border);border-radius:10px;padding:6px 14px;font-size:12px}
.sp-box b{color:var(--gold2);display:block;font-size:15px}

/* Tabs Nav */
.nav-wrap{display:flex;gap:6px;overflow-x:auto;padding:12px 18px;background:#091216;border-bottom:1px solid rgba(255,255,255,0.06)}
.nav-btn{background:transparent;color:var(--muted);padding:10px 18px;border-radius:10px;white-space:nowrap;font-weight:800;font-size:14px}
.nav-btn.active{background:linear-gradient(135deg,rgba(226,196,126,0.22),rgba(226,196,126,0.06));color:var(--gold2);border:1px solid var(--border)}

/* Content */
.container{max-width:1200px;margin:auto;padding:20px}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:18px}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
.card{background:var(--card);border:1px solid rgba(255,255,255,0.08);border-radius:18px;padding:20px;position:relative;overflow:hidden}

/* UI Elements */
.badge{padding:4px 9px;border-radius:20px;font-size:11px;font-weight:800;background:rgba(46,201,160,0.14);color:var(--green)}
.badge.gold{background:rgba(226,196,126,0.14);color:var(--gold2)}
.badge.red{background:rgba(239,109,120,0.14);color:var(--red)}
.btn{background:#182730;color:#fff;border:1px solid var(--border);border-radius:10px;padding:12px 18px;font-weight:800;font-size:13px}
.btn.gold{background:linear-gradient(135deg,#f0d793,#b78e41);color:#12120e;border:none}
.btn.green{background:rgba(46,201,160,0.2);color:var(--green);border-color:rgba(46,201,160,0.35)}
.btn.red{background:rgba(239,109,120,0.2);color:var(--red);border-color:rgba(239,109,120,0.35)}
.btn.small{padding:8px 12px;font-size:12px}
.input{width:100%;background:#081014;border:1px solid var(--border);border-radius:10px;padding:12px;color:#fff;margin:8px 0;font-size:15px;outline:none}

/* Animated SVG Mine Graphics */
.mine-scene{position:relative;width:100%;height:180px;background:linear-gradient(180deg,#122129,#091216);border-radius:14px;overflow:hidden;margin-bottom:14px;border:1px solid var(--border)}
.piston{transform-origin:top;animation:pistonPump 1.2s infinite ease-in-out alternate}
.cogwheel{transform-origin:center;animation:spinCog 3s infinite linear}
.drill-head{animation:drillVibrate 0.15s infinite alternate}
.steam{animation:fadeUp 1.8s infinite ease-out}
.nugget{animation:beltMove 2.2s infinite linear}

@keyframes pistonPump{ 0%{transform:scaleY(0.7)} 100%{transform:scaleY(1.15)} }
@keyframes spinCog{ 100%{transform:rotate(360deg)} }
@keyframes drillVibrate{ 0%{transform:translateY(0)} 100%{transform:translateY(4px)} }
@keyframes fadeUp{ 0%{opacity:0.8;transform:translateY(0) scale(0.8)} 100%{opacity:0;transform:translateY(-25px) scale(1.4)} }
@keyframes beltMove{ 0%{transform:translateX(0)} 100%{transform:translateX(80px)} }

/* Sirens & Jail Animation */
.jail-banner{position:relative;background:linear-gradient(90deg,#481418,#731e26);border:2px solid var(--red);border-radius:16px;padding:18px;margin-bottom:20px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 0 30px rgba(239,109,120,0.3)}
.siren-light{position:absolute;top:0;left:0;right:0;bottom:0;pointer-events:none;border-radius:16px;animation:sirenFlash 0.9s infinite alternate;opacity:0.25}
@keyframes sirenFlash{ 0%{background:rgba(255,0,0,0.4)} 100%{background:rgba(0,120,255,0.4)} }

/* Floating Cash Gain Animation */
.floating-num{position:fixed;pointer-events:none;color:#2ec9a0;font-weight:900;font-size:22px;z-index:100;animation:floatUp 1.4s forwards ease-out;text-shadow:0 2px 10px rgba(0,0,0,0.8)}
@keyframes floatUp{ 0%{opacity:1;transform:translateY(0)} 100%{opacity:0;transform:translateY(-70px)} }

/* Toast */
.toast{position:fixed;bottom:25px;left:50%;transform:translate(-50%,120px);z-index:110;background:#eed28e;color:#12100a;padding:12px 24px;border-radius:12px;font-weight:800;font-size:14px;transition:0.28s;box-shadow:0 15px 40px rgba(0,0,0,0.6);max-width:90%;text-align:center}
.toast.show{transform:translate(-50%,0)}
.toast.bad{background:#ef6d78;color:#fff}
</style>
</head>
<body>

<header class="topbar">
  <div class="logo">
    <div class="mark">R</div>
    <div><h1>RØGN</h1><small>الإمبراطورية الاقتصادية السيادية</small></div>
  </div>
  <div class="stat-pill">
    <div class="sp-box"><span style="color:var(--muted)">كاش باليد:</span> <b id="topCash">0</b></div>
    <div class="sp-box"><span style="color:var(--muted)">خزينة البنك:</span> <b id="topBank">0</b></div>
  </div>
</header>

<div class="nav-wrap">
  <button class="nav-btn active" onclick="tab('estate')">🏛️ الأراضي والعقارات</button>
  <button class="nav-btn" onclick="tab('mines')">⛏️ المناجم والمصانع</button>
  <button class="nav-btn" onclick="tab('market')">📈 البورصة والأسهم</button>
  <button class="nav-btn" onclick="tab('bank')">💳 البنك والقروض</button>
  <button class="nav-btn" onclick="tab('crime')">🔫 الحرامية والسجون</button>
</div>

<main class="container" id="appView"></main>
<div class="toast" id="toast"></div>

<script>
const CFG = __GAME_CONFIG__;
let S = null;
let currentTab = 'estate';

// Synthesized Audio Engine (Web Audio API)
const AudioCtx = window.AudioContext || window.webkitAudioContext;
let actx = null;
function playSfx(type){
  try{
    if(!actx) actx = new AudioCtx();
    const osc = actx.createOscillator();
    const gain = actx.createGain();
    osc.connect(gain);
    gain.connect(actx.destination);
    const now = actx.currentTime;
    if(type === 'cash'){
      osc.frequency.setValueAtTime(580, now);
      osc.frequency.exponentialRampToValueAtTime(1200, now + 0.18);
      gain.gain.setValueAtTime(0.3, now);
      gain.gain.exponentialRampToValueAtTime(0.01, now + 0.25);
      osc.start(now); osc.stop(now + 0.25);
    } else if(type === 'siren'){
      osc.frequency.setValueAtTime(450, now);
      osc.frequency.linearRampToValueAtTime(800, now + 0.25);
      gain.gain.setValueAtTime(0.35, now);
      gain.gain.linearRampToValueAtTime(0.01, now + 0.35);
      osc.start(now); osc.stop(now + 0.35);
    }
  }catch(e){}
}

function spawnFloatNum(txt, e){
  const div = document.createElement('div');
  div.className = 'floating-num';
  div.innerText = txt;
  const x = e ? (e.clientX || window.innerWidth/2) : window.innerWidth/2;
  const y = e ? (e.clientY || window.innerHeight/2) : window.innerHeight/2;
  div.style.left = (x - 40) + 'px';
  div.style.top = (y - 30) + 'px';
  document.body.appendChild(div);
  setTimeout(() => div.remove(), 1400);
}

function fmt(n){ return Number(n||0).toLocaleString('en-US'); }

function toast(msg, bad=false){
  const t = document.getElementById('toast');
  t.innerText = msg;
  t.className = 'toast show' + (bad ? ' bad' : '');
  clearTimeout(t.timer);
  t.timer = setTimeout(() => t.className = 'toast', 2800);
}

async function act(payload, e){
  try{
    const res = await fetch('/api/act', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(payload)
    });
    const d = await res.json();
    if(d.state) S = d.state;
    render();
    toast(d.msg, !d.ok);
    if(d.ok){
      playSfx('cash');
      if(payload.type.includes('collect') || payload.type.includes('sell') || payload.type.includes('crime')){
        spawnFloatNum('+ ربح كاش! 💸', e);
      }
    } else if(payload.type === 'commit_crime'){
      playSfx('siren');
    }
  }catch(err){
    toast('تعذر الاتصال بالخادم!', true);
  }
}

async function loadState(){
  try{
    const res = await fetch('/api/state');
    const d = await res.json();
    S = d.state;
    render();
  }catch(e){}
}

function tab(name){
  currentTab = name;
  document.querySelectorAll('.nav-btn').forEach(b => {
    b.classList.toggle('active', b.getAttribute('onclick').includes(name));
  });
  render();
}

function render(){
  if(!S) return;
  document.getElementById('topCash').innerText = fmt(S.cash) + ' عملة';
  document.getElementById('topBank').innerText = fmt(S.bank) + ' عملة';

  const view = document.getElementById('appView');
  let html = '';

  const jailSeconds = Math.max(0, Math.ceil(S.jail_until - Date.now()/1000));
  if(jailSeconds > 0){
    html += `
    <div class="jail-banner">
      <div class="siren-light"></div>
      <div>
        <b style="font-size:18px;color:#fff">🚔 خلف القضبان — زنزانة التحقيق المركزي!</b>
        <div style="font-size:12px;color:#ffcad0;margin-top:5px">المحكومية متبقي عليها: <b>${jailSeconds} ثانية</b>. جميع أملاكك معلقة تحت الحظر.</div>
      </div>
      <button class="btn gold" onclick="act({type:'bail'}, event)">دفع كفالة الإفراج (35,000 عملة)</button>
    </div>`;
  }

  if(currentTab === 'estate') html += renderEstate();
  if(currentTab === 'mines') html += renderMines();
  if(currentTab === 'market') html += renderMarket();
  if(currentTab === 'bank') html += renderBank();
  if(currentTab === 'crime') html += renderCrime();

  view.innerHTML = html;
}

// 1. الأراضي والعقارات
function renderEstate(){
  let landsHtml = S.lands.map(l => {
    const dist = CFG.districts[l.district];
    const b = l.building ? CFG.buildings[l.building] : null;
    return `
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:start">
        <div>
          <span class="badge gold">${dist.name}</span>
          <h3 style="margin:8px 0 3px">صك ملكية #${l.id}</h3>
        </div>
        <span class="badge">${b ? 'مشروع مشيّد' : 'أرض فضاء'}</span>
      </div>
      <p style="color:var(--muted);font-size:12px">${b ? b.name + ' — ' + b.desc : 'أرض استثمارية خام جاهزة للتراخيص.'}</p>
      
      ${b ? `
        <div style="background:#091216;padding:12px;border-radius:12px;margin:12px 0;border:1px solid rgba(46,201,160,0.2)">
          <div style="font-size:11px;color:var(--muted)">الإيجار المتراكم بخزنة العقار:</div>
          <b style="color:var(--green);font-size:22px">${fmt(Math.floor(l.rent_pool))} عملة</b>
          <div style="font-size:11px;color:var(--muted);margin-top:3px">معدل العائد: ${fmt(b.rent)} عملة / دقيقة</div>
        </div>
        <button class="btn green" style="width:100%" onclick="act({type:'collect_rent', land_id:${l.id}}, event)">💰 تحصيل الأرباح الآن</button>
      ` : `
        <div style="margin:12px 0">
          <label style="font-size:11px;color:var(--muted)">اختر المشروع المعتمد للحي:</label>
          <select class="input" id="build-${l.id}">
            ${Object.keys(CFG.buildings).filter(k => CFG.buildings[k].districts.includes(l.district)).map(k => `
              <option value="${k}">${CFG.buildings[k].name} (التكلفة: ${fmt(CFG.buildings[k].cost)} عملة)</option>
            `).join('')}
          </select>
          <button class="btn gold" style="width:100%" onclick="act({type:'build_property', land_id:${l.id}, building:document.getElementById('build-${l.id}').value}, event)">🏗️ تشييد المبنى فوراً</button>
        </div>
      `}
    </div>`;
  }).join('');

  return `
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:16px">
    <div><h2>🏛️ الأراضي والعقارات المملوكة</h2><p style="color:var(--muted);margin:0;font-size:12px">العقارات تضخ عوائد إيجار مستمرة في حسابك.</p></div>
    <span class="badge gold">${S.lands.length} صكوك رسمية</span>
  </div>
  <div class="grid3">${landsHtml}</div>
  
  <h2 style="margin:30px 0 14px">🛒 شراء صكوك أراضٍ جديدة في المخططات</h2>
  <div class="grid3">
    ${Object.keys(CFG.districts).map(k => {
      const d = CFG.districts[k];
      return `
      <div class="card">
        <h3 style="margin:0 0 6px">${d.name}</h3>
        <p style="color:var(--muted);font-size:12px;min-height:38px">${d.desc}</p>
        <div style="font-size:22px;color:var(--gold2);font-weight:900;margin:12px 0">${fmt(d.land_price)} عملة</div>
        <button class="btn gold" style="width:100%" onclick="act({type:'buy_land', district:'${k}'}, event)">امتلاك صك الأرض</button>
      </div>`;
    }).join('')}
  </div>`;
}

// 2. المناجم والمصانع بأنيميشن حركي جبار
function renderMines(){
  let minesHtml = S.mines.map(m => {
    const s = CFG.mines[m.kind];
    const oreColor = m.kind==='gold'?'#ffd700':(m.kind==='copper'?'#e87d46':'#94a3b8');
    return `
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center">
        <h3>⛏️ ${s.name} #${m.id}</h3>
        <span class="badge gold">خط حفر شغال</span>
      </div>

      <!-- Animated Industrial Engine -->
      <div class="mine-scene">
        <svg viewBox="0 0 400 180" width="100%" height="100%">
          <!-- Background Mountain & Shaft -->
          <polygon points="0,180 80,60 180,180" fill="#142129"/>
          <rect x="210" y="30" width="16" height="150" fill="#0c151a"/>
          <!-- Steam vent -->
          <circle cx="218" cy="25" r="7" fill="#fff" class="steam"/>
          <circle cx="224" cy="18" r="5" fill="#fff" class="steam" style="animation-delay:0.5s"/>
          <!-- Moving Piston -->
          <g transform="translate(190,40)">
            <rect x="0" y="0" width="12" height="60" fill="#334155" class="piston"/>
            <rect x="-8" y="55" width="28" height="14" fill="#64748b"/>
          </g>
          <!-- Rotating Cogwheel -->
          <g class="cogwheel" style="transform-origin: 290px 90px">
            <circle cx="290" cy="90" r="28" fill="#1e293b" stroke="${oreColor}" stroke-width="4" stroke-dasharray="8 6"/>
            <circle cx="290" cy="90" r="10" fill="#475569"/>
          </g>
          <!-- Drill Mast and Vibrating Bit -->
          <line x1="80" y1="180" x2="80" y2="40" stroke="#475569" stroke-width="8"/>
          <g class="drill-head" transform="translate(70,90)">
            <polygon points="10,0 2,40 18,40" fill="${oreColor}"/>
          </g>
          <!-- Conveyor Belt with moving Ore -->
          <rect x="250" y="140" width="150" height="10" rx="4" fill="#1e293b"/>
          <circle cx="260" cy="136" r="5" fill="${oreColor}" class="nugget"/>
          <circle cx="295" cy="136" r="6" fill="${oreColor}" class="nugget" style="animation-delay:0.7s"/>
          <circle cx="330" cy="136" r="5" fill="${oreColor}" class="nugget" style="animation-delay:1.4s"/>
        </svg>
      </div>

      <div style="background:#091216;padding:12px;border-radius:12px;margin:12px 0">
        <div style="display:flex;justify-content:space-between;font-size:12px">
          <span>خام المخزن الجاهز:</span>
          <b>${fmt(Math.floor(m.stock))} / ${fmt(m.cap)} وحدة</b>
        </div>
        <div style="font-size:11px;color:var(--muted);margin-top:6px">الحفارات: <b>${m.machines}</b> | العمالة: <b>${m.workers}</b></div>
      </div>

      <div style="display:flex;gap:6px;flex-wrap:wrap">
        <button class="btn green small" onclick="act({type:'mine_upgrade', id:${m.id}, up:'sell_ore'}, event)">بيع الخام كاش</button>
        <button class="btn small" onclick="act({type:'mine_upgrade', id:${m.id}, up:'machine'}, event)">+حفارة (${fmt(s.m_cost)})</button>
        <button class="btn small" onclick="act({type:'mine_upgrade', id:${m.id}, up:'workers'}, event)">+4 عمال (${fmt(s.w_cost)})</button>
      </div>
    </div>`;
  }).join('');

  let invHtml = Object.keys(CFG.products).map(k => {
    const p = CFG.products[k];
    const qty = S.inventory[k] || 0;
    return `
    <div class="card" style="text-align:center">
      <h4 style="margin:0">${p.name}</h4>
      <div style="font-size:26px;font-weight:900;color:var(--green);margin:10px 0">${fmt(qty)} قطعة</div>
      <div style="font-size:12px;color:var(--muted);margin-bottom:12px">قيمة التصدير: ${fmt(p.price)} عملة</div>
      <button class="btn gold small" style="width:100%" onclick="act({type:'sell_product', product:'${k}'}, event)">تصدير للسوق العالمي</button>
    </div>`;
  }).join('');

  return `
  <h2>⛏️ المناجم وخطوط استخراج الثروات</h2>
  <div class="grid2">${minesHtml}</div>

  <h2 style="margin:30px 0 14px">🏭 المستودع والمنتجات المصنّعة</h2>
  <div class="grid3">${invHtml}</div>

  <h2 style="margin:30px 0 14px">🏗️ تأسيس مجمعات صناعية</h2>
  <div class="grid3">
    ${Object.keys(CFG.factories).map(k => {
      const f = CFG.factories[k];
      return `
      <div class="card">
        <h3>${f.name}</h3>
        <p style="color:var(--muted);font-size:12px">${f.desc}</p>
        <div style="font-size:18px;color:var(--gold2);font-weight:900;margin:10px 0">${fmt(f.cost)} عملة</div>
        <button class="btn gold" style="width:100%" onclick="act({type:'buy_factory', factory:'${k}'}, event)">تدشين المجمع</button>
      </div>`;
    }).join('')}
  </div>`;
}

// 3. البورصة والأسواق
function renderMarket(){
  return `
  <h2>📈 البورصة العامة والأسواق المالية</h2>
  <div class="grid2">
    ${Object.keys(CFG.assets).map(k => {
      const a = CFG.assets[k];
      const p = S.prices[k];
      const own = S.holdings[k] || 0;
      return `
      <div class="card">
        <div style="display:flex;justify-content:space-between;align-items:start">
          <div><h3 style="margin:0">${a.name}</h3><small style="color:var(--gold)">رمز: ${a.symbol}</small></div>
          <div style="font-size:24px;font-weight:900;color:var(--gold2)">${fmt(p)} عملة</div>
        </div>
        <div style="font-size:12px;color:var(--muted);margin:12px 0">رصيدك في المحفظة: <b>${fmt(own)} حصة</b></div>
        <div style="display:flex;gap:8px">
          <input class="input" style="margin:0;width:90px" type="number" value="1" id="stk-${k}">
          <button class="btn gold" style="flex:1" onclick="act({type:'trade_stock', asset:'${k}', side:'buy', qty:document.getElementById('stk-${k}').value}, event)">شراء</button>
          <button class="btn" style="flex:1" onclick="act({type:'trade_stock', asset:'${k}', side:'sell', qty:document.getElementById('stk-${k}').value}, event)">بيع</button>
        </div>
      </div>`;
    }).join('')}
  </div>`;
}

// 4. البنك والقروض
function renderBank(){
  return `
  <h2>💳 البنك المركزي والخزينة الملكية</h2>
  <div class="grid2">
    <div class="card">
      <h3>🏦 الإيداع والسحب النقدي</h3>
      <p style="color:var(--muted);font-size:12px">الأموال المودعة بالبنك محمية بقفل سيادي ضد الحرامية.</p>
      <input class="input" type="number" id="bankAmt" placeholder="اكتب المبلغ هنا...">
      <div style="display:flex;gap:8px;margin-top:10px">
        <button class="btn gold" style="flex:1" onclick="act({type:'bank_op', mode:'in', amt:document.getElementById('bankAmt').value}, event)">إيداع في الخزينة</button>
        <button class="btn" style="flex:1" onclick="act({type:'bank_op', mode:'out', amt:document.getElementById('bankAmt').value}, event)">سحب كاش باليد</button>
      </div>
    </div>

    <div class="card">
      <h3>📋 القروض والتسهيلات الائتمانية</h3>
      <p style="color:var(--muted);font-size:12px">تمويلات استثمارية فورية للتوسع السريع بفائدة 18% فقط.</p>
      ${S.loan > 0 ? `
        <div style="background:#2d1215;padding:14px;border-radius:12px;border:1px solid var(--red);margin-bottom:12px">
          <div style="font-size:12px;color:#ffcad0">إجمالي الدين المطلوب سداده:</div>
          <b style="font-size:24px;color:#fff">${fmt(S.loan)} عملة</b>
        </div>
        <button class="btn green" style="width:100%" onclick="act({type:'pay_loan'}, event)">سداد كامل القرض وتصفية الدين</button>
      ` : `
        <div style="display:flex;gap:8px;flex-direction:column">
          <button class="btn" onclick="act({type:'take_loan', amt:100000}, event)">طلب تمويل سريع (100,000 عملة)</button>
          <button class="btn" onclick="act({type:'take_loan', amt:300000}, event)">قرض تطوير عقاري (300,000 عملة)</button>
          <button class="btn gold" onclick="act({type:'take_loan', amt:1000000}, event)">تسهيل استثماري مليوني (1,000,000 عملة)</button>
        </div>
      `}
    </div>
  </div>`;
}

// 5. الحرامية والسرقات
function renderCrime(){
  return `
  <h2>🔫 العمليات الخاصة وعالم الحرامية</h2>
  <p style="color:var(--muted);font-size:12px;margin-bottom:18px">الضربات السريعة تجني ملايين، لكن الدوريات وعيون المباحث تترصد لك.</p>
  <div class="grid3">
    ${Object.keys(CFG.crimes).map(k => {
      const c = CFG.crimes[k];
      return `
      <div class="card">
        <h3 style="margin:0 0 6px">${c.name}</h3>
        <p style="color:var(--muted);font-size:12px;min-height:36px">${c.desc}</p>
        <div style="font-size:12px;color:var(--gold2);margin:12px 0">
          الغنيمة: <b>${fmt(c.reward[0])} - ${fmt(c.reward[1])} عملة</b><br>
          نسبة المداهمة: <b style="color:var(--red)">${Math.round(c.risk * 100)}%</b>
        </div>
        <button class="btn red" style="width:100%" onclick="act({type:'commit_crime', crime:'${k}'}, event)">تنفيذ السطو الآن</button>
      </div>`;
    }).join('')}
  </div>`;
}

setInterval(loadState, 3500);
loadState();
</script>
</body>
</html>'''

if __name__ == "__main__":
    server = Server(("0.0.0.0", PORT), Handler)
    print(f"RØGN High-Grade Engine Running on Port {PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()