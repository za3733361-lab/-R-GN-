"""
RØGN EMPIRE — ملف الموازنة والبيانات (Balance & Content)
========================================================
كل أرقام اللعبة موجودة هنا. أي تعديل في التوازن يتم من هذا الملف فقط.
"""

# ─── أسواق المال والأسهم والسلع ───────────────────────────────
ASSETS = {
    "gold":   {"name": "سبائك الذهب الخالص",      "symbol": "XAU",  "base": 3400, "vol": 0.010},
    "copper": {"name": "خام النحاس الصناعي",       "symbol": "CU",   "base": 72,   "vol": 0.014},
    "iron":   {"name": "حديد تسليح مقوّى",         "symbol": "FE",   "base": 48,   "vol": 0.012},
    "tech":   {"name": "سهم تقنية RØGN الذكية",   "symbol": "ROGN", "base": 520,  "vol": 0.022},
    "energy": {"name": "صندوق الطاقة والصناعة",    "symbol": "ATOM", "base": 310,  "vol": 0.016},
}

# ─── مخططات المدينة ───────────────────────────────────────────
DISTRICTS = {
    "d1": {"name": "القطاع السكني (A-1)",           "land_price": 50000},
    "d2": {"name": "داون تاون المال والأعمال (B-2)", "land_price": 250000},
    "d3": {"name": "الواجهة البحرية الملكية (C-3)",   "land_price": 1000000},
}

# ─── المباني ──────────────────────────────────────────────────
BUILDINGS = {
    "house":     {"name": "فيلا مودرن",        "cost": 40000,   "rent": 1500,   "tier": 1,
                  "desc": "تصميم معماري عصري وحديقة خاصة."},
    "apartment": {"name": "عمارة سكنية فاخرة",  "cost": 180000,  "rent": 7500,   "tier": 2,
                  "desc": "وحدات استثمارية بتدفق نقدي دائم."},
    "mall":      {"name": "مجمع تجاري ضخم",    "cost": 600000,  "rent": 28000,  "tier": 3,
                  "desc": "محلات ومطاعم وأرباح تجارية مستمرة."},
    "tower":     {"name": "ناطحة سحاب RØGN",   "cost": 2800000, "rent": 130000, "tier": 4,
                  "desc": "أعلى برج في العاصمة، أرباح خيالية ونفوذ سيادي."},
}

# ─── المناجم ──────────────────────────────────────────────────
MINE_SPECS = {
    "copper": {"name": "منجم النحاس", "cost": 150000, "rate": 30,  "cap": 3000,
               "m_cost": 50000,  "w_cost": 18000},
    "iron":   {"name": "منجم الحديد",  "cost": 280000, "rate": 50,  "cap": 4500,
               "m_cost": 75000,  "w_cost": 25000},
    "gold":   {"name": "منجم الذهب",   "cost": 1100000, "rate": 2.2, "cap": 350,
               "m_cost": 300000, "w_cost": 95000},
}

# ─── السيارات (شراء / بيع / أسطول تأجير) ─────────────────────
# rent = الدخل بالدقيقة إذا وضعت السيارة في أسطول التأجير
# floor = الحد الأدنى لقيمة السيارة كنسبة من سعر الشراء (الاستهلاك)
CAR_SPECS = {
    "family": {"name": "سيارة عائلية اقتصادية", "cost": 65000,   "rent": 350,   "floor": 0.35,
               "desc": "عملية وموفرة، دخل تأجير متواضع ومستقر."},
    "sport":  {"name": "سيارة رياضية فارهة",    "cost": 220000,  "rent": 1600,  "floor": 0.45,
               "desc": "أنيقة تجذب زبائن النخبة للتأجير."},
    "super":  {"name": "سوبركار إصدار محدود",    "cost": 780000,  "rent": 6500,  "floor": 0.55,
               "desc": "ندرة عالية وأجور تأجير باهظة."},
    "hyper":  {"name": "هايبركار أسطورية",       "cost": 2400000, "rent": 22000, "floor": 0.65,
               "desc": "تحفة متحركة، دخل خيالي لكل دقيقة تشغيل."},
}

# ─── الجزر ────────────────────────────────────────────────────
ISLANDS = {
    "palm":  {"name": "جزيرة النخيل",        "price": 1200000, "income": 6500,
              "desc": "شاطئ استوائي ومنتجع سياحي عائلي."},
    "coral": {"name": "جزيرة المرجان",        "price": 3600000, "income": 19000,
              "desc": "شعاب مرجانية نادرة وغوص عالمي المستوى."},
    "royal": {"name": "الجزيرة الملكية الخاصة", "price": 9500000, "income": 55000,
              "desc": "مملكة خاصة بمراسي يخوت وحصن مالي مستقل."},
}

# ─── العمليات الإجرامية التقليدية ────────────────────────────
CRIMES = {
    "hack":  {"name": "اختراق شبكة بنكية",          "reward": (3500, 10000),    "risk": 0.25, "jail": 25},
    "heist": {"name": "سطو مسلح على متجر مجوهرات",   "reward": (28000, 70000),   "risk": 0.45, "jail": 60},
    "vault": {"name": "تفجير خزانة البنك المركزي",   "reward": (130000, 500000), "risk": 0.72, "jail": 120},
}

# ─── المنافسون (لاعبون آخرون / شخصيات ذكاء اصطناعي) ──────────
# net = صافي ثروتهم عند البدء، تنمو مع الوقت
# guard = قوة حراستهم (ترفع احتمال الفشل عند سرقتهم)
# loot_pct = نسبة الغنيمة من ثروتهم عند نجاح السطو
# attack_pct = نسبة ما يسرقونه من كاشك إذا هاجموك ونجحت محاولتهم
RIVALS = {
    "r1": {"name": "أبو العبد",          "net": 800000,   "growth": 0.004, "guard": 0.25,
           "loot_pct": 0.07, "attack_pct": 0.05, "jail": 45,  "emoji": "🕴️"},
    "r2": {"name": "سارة القابضة",       "net": 2500000,  "growth": 0.006, "guard": 0.40,
           "loot_pct": 0.08, "attack_pct": 0.07, "jail": 70,  "emoji": "💼"},
    "r3": {"name": "شركة الشمال القابضة", "net": 9000000,  "growth": 0.008, "guard": 0.55,
           "loot_pct": 0.10, "attack_pct": 0.10, "jail": 100, "emoji": "🏢"},
    "r4": {"name": "المعلم كريم",         "net": 26000000, "growth": 0.010, "guard": 0.70,
           "loot_pct": 0.12, "attack_pct": 0.14, "jail": 150, "emoji": "👑"},
}

# ─── مستويات الحماية ──────────────────────────────────────────
SECURITY_COST = {1: 80000, 2: 200000, 3: 500000, 4: 1200000, 5: 3000000}
SECURITY_NAMES = {
    0: "بلا حماية", 1: "دورية ليلية", 2: "كاميرات مراقبة",
    3: "حراس مسلحون", 4: "درع رقمي", 5: "حصن منيع",
}

# ─── إعدادات عامة ─────────────────────────────────────────────
BAIL_COST = 40000
RIVAL_ATTACK_EVERY = 100      # ثانية بين محاولات هجوم المنافسين
MIN_COLLECT = 100             # حد أدنى للتحصيل اليدوي
SCHEMA = 2
"""
RØGN EMPIRE — خادم الشبكة (HTTP Server)
=======================================
واجهة JSON بسيطة + تقديم ملفات الواجهة الثابتة.
"""

import os
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

import config as C
import engine as E

PORT = int(os.environ.get("PORT", "8765"))
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")


class Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True


def public_config():
    """كل الثوابت التي تحتاجها الواجهة (لا أسرار هنا)."""
    return {
        "assets": C.ASSETS,
        "districts": C.DISTRICTS,
        "buildings": C.BUILDINGS,
        "mines": C.MINE_SPECS,
        "cars": C.CAR_SPECS,
        "islands": C.ISLANDS,
        "crimes": C.CRIMES,
        "rivals": C.RIVALS,
        "security_cost": C.SECURITY_COST,
        "security_names": C.SECURITY_NAMES,
        "bail_cost": C.BAIL_COST,
        "schema": C.SCHEMA,
    }


def snapshot():
    return {
        "state": E.state,
        "net_worth": E.net_worth(),
        "now": E.now(),
    }


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, content, c_type="application/json"):
        b = content.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", c_type + "; charset=utf-8")
        self.send_header("Content-Length", str(len(b)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(b)

    def serve_static(self, path):
        if path in ("/", "/index.html"):
            fname = "index.html"
        else:
            fname = os.path.basename(path)  # منع التجوال خارج المجلد
        fpath = os.path.join(STATIC_DIR, fname)
        if not os.path.exists(fpath):
            self.reply(404, "Not Found", "text/plain")
            return
        ext = os.path.splitext(fpath)[1].lower()
        mime = {".html": "text/html", ".css": "text/css", ".js": "application/javascript",
                ".png": "image/png", ".jpg": "image/jpeg", ".svg": "image/svg+xml",
                ".json": "application/json", ".ico": "image/x-icon"}.get(ext, "text/plain")
        with open(fpath, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/state":
            with E.LOCK:
                E.run_simulation()
                E.save_state()
                self.reply(200, json.dumps({"ok": True, **snapshot()}, ensure_ascii=False))
            return
        if path == "/api/config":
            self.reply(200, json.dumps(public_config(), ensure_ascii=False))
            return
        self.serve_static(path)

    def do_POST(self):
        if urlparse(self.path).path == "/api/act":
            try:
                length = int(self.headers.get("Content-Length", 0))
                payload = json.loads(self.rfile.read(length).decode("utf-8"))
            except Exception:
                self.reply(400, json.dumps({"ok": False, "msg": "بيانات غير صالحة"}))
                return
            with E.LOCK:
                E.run_simulation()
                ok, msg = E.execute_action(payload)
                E.save_state()
                self.reply(200, json.dumps({"ok": ok, "msg": msg, **snapshot()}, ensure_ascii=False))
            return
        self.reply(404, "Not Found", "text/plain")

    def log_message(self, format, *args):
        pass


if __name__ == "__main__":
    server = Server(("0.0.0.0", PORT), Handler)
    print(f"RØGN EMPIRE Studio — Server live on 0.0.0.0:{PORT}")
    print(f"Schema v{C.SCHEMA} | save: {E.SAVE_FILE}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
"""
RØGN EMPIRE — محرك اللعبة (Game Engine)
======================================
الحالة، المحاكاة الزمنية، وكل الإجراءات المتاحة للاعب.
لا شيء هنا يعرف شيئاً عن الشبكة أو الواجهة.
"""

import os
import json
import time
import random
import threading

import config as C

SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rogn_studio_save.json")
LEGACY_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "rogn_master_save.json")
LOCK = threading.RLock()


def now():
    return time.time()


# ─────────────────────────────────────────────────────────────
#  الحالة
# ─────────────────────────────────────────────────────────────
def initial_state():
    prices, hist = {}, {}
    for k, v in C.ASSETS.items():
        prices[k] = v["base"]
        hist[k] = [v["base"]] * 25
    return {
        "schema": C.SCHEMA,
        "cash": 250000,
        "bank": 300000,
        "loan": 0,
        "jail_until": 0,
        "prices": prices,
        "history": hist,
        "last_market": now(),
        "holdings": {k: 0 for k in C.ASSETS},
        "lands": [
            {"id": 1, "district": "d1", "grid_idx": 4, "building": "house",
             "rent_pool": 0, "last_rent": now()}
        ],
        "mines": [
            {"id": 1, "kind": "copper", "stock": 250.0, "machines": 1,
             "workers": 4, "last": now()}
        ],
        "cars": [],
        "islands": [],
        "security": 0,
        "rivals": [
            {"id": rid, "net": spec["net"], "last": now()}
            for rid, spec in C.RIVALS.items()
        ],
        "next_rival_attack": now() + C.RIVAL_ATTACK_EVERY,
        "stats": {"earned": 0, "stolen": 0, "lost": 0},
        "logs": [
            [time.strftime("%H:%M"), "تم تشغيل محرك RØGN EMPIRE 2.0 — استوديو التصميم الأول."],
            [time.strftime("%H:%M"), "اقتصاد حي: أسواق، عقارات، سيارات، جزر، ومنافسون حقيقون."],
        ],
    }


def migrate_legacy():
    """استرجاع تقدم اللاعب من النسخة القديمة إن وجد."""
    if not os.path.exists(LEGACY_FILE):
        return None
    try:
        with open(LEGACY_FILE, "r", encoding="utf-8") as f:
            old = json.load(f)
        if "cash" not in old:
            return None
        st = initial_state()
        st["cash"] = old.get("cash", st["cash"])
        st["bank"] = old.get("bank", st["bank"])
        st["loan"] = old.get("loan", 0)
        st["holdings"] = old.get("holdings", st["holdings"])
        st["prices"] = old.get("prices", st["prices"])
        st["history"] = old.get("history", st["history"])
        st["last_market"] = old.get("last_market", now())
        st["lands"] = old.get("lands", st["lands"])
        st["mines"] = old.get("mines", st["mines"])
        st["logs"].append([time.strftime("%H:%M"), "تم ترحيل أرشيف إمبراطوريتك من النسخة القديمة."])
        return st
    except Exception:
        return None


def load_state():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
            if d.get("schema") == C.SCHEMA and "lands" in d:
                return d
        except Exception:
            pass
    mig = migrate_legacy()
    return mig if mig else initial_state()


state = load_state()


def save_state():
    tmp = SAVE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False)
    os.replace(tmp, SAVE_FILE)


def log_msg(txt):
    state["logs"].insert(0, [time.strftime("%H:%M"), txt])
    state["logs"] = state["logs"][:40]


# ─────────────────────────────────────────────────────────────
#  المحاكاة الزمنية (تعمل مع كل طلب)
# ─────────────────────────────────────────────────────────────
def run_simulation():
    curr = now()

    # 1) إيجارات العقارات
    for l in state["lands"]:
        b = C.BUILDINGS.get(l.get("building"))
        if b:
            elapsed = curr - l.get("last_rent", curr)
            l["rent_pool"] = round(l.get("rent_pool", 0) + (b["rent"] / 60.0) * (elapsed / 2.0), 1)
            l["last_rent"] = curr

    # 2) إنتاج المناجم
    for m in state["mines"]:
        s = C.MINE_SPECS[m["kind"]]
        elapsed = curr - m.get("last", curr)
        eff = min(1.0, m["workers"] / max(1, m["machines"] * 4))
        yield_rate = (m["machines"] * s["rate"] * eff) / 60.0
        m["stock"] = min(float(s["cap"]), m["stock"] + yield_rate * elapsed)
        m["last"] = curr

    # 3) أسطول السيارات: دخل التأجير + استهلاك القيمة
    for c in state["cars"]:
        spec = C.CAR_SPECS[c["kind"]]
        elapsed = curr - c.get("last_rent", now())
        c["rent_pool"] = round(c.get("rent_pool", 0) + (spec["rent"] / 60.0) * (elapsed / 2.0), 1)
        c["last_rent"] = curr
        floor_val = spec["cost"] * spec["floor"]
        c["value"] = round(max(floor_val, c["value"] * (1 - 0.001 * elapsed)), 0)

    # 4) دخل الجزر
    for isl in state["islands"]:
        spec = C.ISLANDS[isl["kind"]]
        elapsed = curr - isl.get("last", now())
        isl["income_pool"] = round(isl.get("income_pool", 0) + (spec["income"] / 60.0) * (elapsed / 2.0), 1)
        isl["last"] = curr

    # 5) نبض البورصة
    if (curr - state.get("last_market", curr)) >= 3.0:
        for k, a in C.ASSETS.items():
            p = float(state["prices"][k])
            p *= 1 + (random.random() - 0.492) * a["vol"]
            p = max(a["base"] * 0.4, min(a["base"] * 2.8, p))
            state["prices"][k] = round(p, 1)
            state["history"][k].append(p)
            state["history"][k] = state["history"][k][-25:]
        state["last_market"] = curr

    # 6) نمو ثروات المنافسين + محاولات الهجوم عليك
    for r in state["rivals"]:
        spec = C.RIVALS[r["id"]]
        elapsed = curr - r.get("last", now())
        r["net"] = round(r["net"] * (1 + spec["growth"]) ** (elapsed / 60.0), 0)
        r["last"] = curr

    if curr >= state.get("next_rival_attack", 0):
        state["next_rival_attack"] = curr + C.RIVAL_ATTACK_EVERY
        r = random.choice(state["rivals"])
        spec = C.RIVALS[r["id"]]
        sec = state.get("security", 0)
        success_p = max(0.05, 0.50 - sec * 0.09)
        if random.random() < success_p:
            loss = int(min(state["cash"], state["cash"] * spec["attack_pct"] * random.uniform(0.7, 1.3)))
            if loss > 0:
                state["cash"] -= loss
                state["stats"]["lost"] += loss
                log_msg(f"⚠️ هاجمك {spec['emoji']} {spec['name']} وانسلب {loss:,} من كاشك! الحماية تصدّ ذلك.")
        else:
            log_msg(f"🛡️ صدّ حراسك هجوم {spec['emoji']} {spec['name']} قبل وصوله لخزنتك.")


# ─────────────────────────────────────────────────────────────
#  الصافي والثروة
# ─────────────────────────────────────────────────────────────
def net_worth():
    nw = state["cash"] + state["bank"]
    for k, v in state["holdings"].items():
        nw += v * state["prices"].get(k, 0)
    for l in state["lands"]:
        nw += C.DISTRICTS[l["district"]]["land_price"]
        if l.get("building"):
            nw += C.BUILDINGS[l["building"]]["cost"]
    for c in state["cars"]:
        nw += c["value"]
    for isl in state["islands"]:
        nw += C.ISLANDS[isl["kind"]]["price"]
    return int(nw)


# ─────────────────────────────────────────────────────────────
#  الإجراءات
# ─────────────────────────────────────────────────────────────
def _int(d, key, default=0):
    try:
        return int(d.get(key, default))
    except Exception:
        return default


def execute_action(d):
    t = d.get("type")

    if now() < state.get("jail_until", 0) and t not in ("bail", "status"):
        return False, f"أنت بالسجن! متبقي: {int(state['jail_until'] - now())} ثانية أو ادفع الكفالة."

    # ── كفالة ──
    if t == "bail":
        if now() >= state.get("jail_until", 0):
            return False, "أنت طليق بالفعل."
        if state["cash"] < C.BAIL_COST:
            return False, f"الكفالة {C.BAIL_COST:,} عملة وسيولتك لا تكفي."
        state["cash"] -= C.BAIL_COST
        state["jail_until"] = 0
        log_msg(f"تم سداد كفالة {C.BAIL_COST:,} وإخلاء سبيلك فوراً.")
        return True, "خرجت من السجن بنجاح! احذر من الدوريات."

    # ── البنك ──
    if t == "bank_op":
        amt = _int(d, "amt")
        if amt <= 0:
            return False, "أدخل مبلغاً صحيحاً أكبر من صفر."
        if d.get("mode") == "in":
            if amt > state["cash"]:
                return False, "الكاش باليد لا يكفي."
            state["cash"] -= amt
            state["bank"] += amt
            log_msg(f"إيداع بنكي بقيمة +{amt:,} عملة.")
            return True, "تم حفظ الأموال بالخزينة الملكية."
        amt = _int(d, "amt")
        if amt > state["bank"]:
            return False, "رصيد البنك لا يكفي."
        state["bank"] -= amt
        state["cash"] += amt
        log_msg(f"سحب كاش بقيمة {amt:,} عملة.")
        return True, "تم السحب إلى كاشك بنجاح."

    # ── القروض ──
    if t == "take_loan":
        if state["loan"] > 0:
            return False, "لديك قرض غير مسدد حالياً."
        amt = _int(d, "amt")
        if amt not in (150000, 500000, 1500000):
            return False, "مبلغ القرض غير مطابق للخيارات."
        state["loan"] = int(amt * 1.18)
        state["cash"] += amt
        log_msg(f"استلام تمويل مصرفي +{amt:,} (الدين: {state['loan']:,}).")
        return True, f"تم إيداع القرض. المطلوب سداده: {state['loan']:,} عملة."

    if t == "pay_loan":
        if state["loan"] <= 0:
            return False, "ليس عليك أي ديون مسجلة."
        if state["cash"] < state["loan"]:
            return False, "لا تملك الكاش الكافي لسداد الدين."
        state["cash"] -= state["loan"]
        log_msg(f"سداد كامل الدين البنكي ({state['loan']:,} عملة).")
        state["loan"] = 0
        return True, "تم تصفية القرض وسجلك الائتماني ممتاز!"

    # ── الأراضي ──
    if t == "buy_land":
        dist_id = d.get("district")
        if dist_id not in C.DISTRICTS:
            return False, "المخطط غير موجود."
        price = C.DISTRICTS[dist_id]["land_price"]
        if state["cash"] < price:
            return False, f"تحتاج {price:,} عملة لشراء صك الأرض."
        used = [l.get("grid_idx", 0) for l in state["lands"]]
        free = [i for i in range(9) if i not in used]
        if not free:
            return False, "العاصمة ممتلئة! لا توجد أراضٍ فضاء متبقية."
        state["cash"] -= price
        new_id = max([l["id"] for l in state["lands"]] + [0]) + 1
        state["lands"].append({
            "id": new_id, "district": dist_id, "grid_idx": free[0],
            "building": None, "rent_pool": 0, "last_rent": now(),
        })
        log_msg(f"شراء صك الأرض #{new_id} في {C.DISTRICTS[dist_id]['name']}.")
        return True, "مبروك! تم تسجيل الصك باسمك وتثبيت موقعك بالخريطة 3D."

    # ── البناء ──
    if t == "build_property":
        land = next((l for l in state["lands"] if l["id"] == _int(d, "land_id")), None)
        if not land or land.get("building"):
            return False, "الأرض غير متوفرة أو مشيدة بالفعل."
        b_kind = d.get("building")
        if b_kind not in C.BUILDINGS:
            return False, "المشروع غير معتمد."
        cost = C.BUILDINGS[b_kind]["cost"]
        if state["cash"] < cost:
            return False, f"تكلفة التشييد {cost:,} عملة."
        state["cash"] -= cost
        land["building"] = b_kind
        land["rent_pool"] = 0
        land["last_rent"] = now()
        log_msg(f"تشييد [{C.BUILDINGS[b_kind]['name']}] على صك #{land['id']}!")
        return True, "تم التشييد وارتفع مجسمه الآن في المدينة ثلاثية الأبعاد!"

    if t == "collect_rent":
        land = next((l for l in state["lands"] if l["id"] == _int(d, "land_id")), None)
        if not land:
            return False, "الصك غير موجود."
        amt = int(land.get("rent_pool", 0))
        if amt < C.MIN_COLLECT:
            return False, "الإيجار المجمع ضئيل حالياً، انتظر قليلاً."
        land["rent_pool"] = 0
        state["cash"] += amt
        state["stats"]["earned"] += amt
        log_msg(f"تحصيل إيجارات بقيمة +{amt:,} من صك #{land['id']}.")
        return True, f"تم استلام {amt:,} عملة كاش أرباح صافية!"

    # ── المناجم ──
    if t == "mine_upgrade":
        mine = next((m for m in state["mines"] if m["id"] == _int(d, "id")), None)
        if not mine:
            return False, "المنجم غير موجود."
        s = C.MINE_SPECS[mine["kind"]]
        up = d.get("up")
        if up == "machine":
            if state["cash"] < s["m_cost"]:
                return False, "السيولة لا تكفي لشراء الحفارة."
            state["cash"] -= s["m_cost"]
            mine["machines"] += 1
            return True, "تم تشغيل رأس حفر إضافي بالمنجم!"
        if up == "workers":
            if state["cash"] < s["w_cost"]:
                return False, "السيولة لا تكفي لعقود العمال."
            state["cash"] -= s["w_cost"]
            mine["workers"] += 4
            return True, "تم توظيف طاقم تعدين جديد!"
        if up == "sell_ore":
            st = mine["stock"]
            if st < 1:
                return False, "مستودع الخام فارغ حالياً."
            p = state["prices"][mine["kind"]]
            tot = int(st * p)
            mine["stock"] = 0
            state["cash"] += tot
            state["stats"]["earned"] += tot
            log_msg(f"تصدير خام المنجم #{mine['id']} مقابل {tot:,} عملة.")
            return True, f"تم بيع الخام بالكامل وجنيت {tot:,} عملة كاش!"

    # ── حجز منجم جديد ──
    if t == "mine_buy":
        kind = d.get("kind")
        if kind not in C.MINE_SPECS:
            return False, "المنجم غير متوفر."
        if any(m["kind"] == kind for m in state["mines"]):
            return False, "أنت تملك هذا المنجم بالفعل."
        s = C.MINE_SPECS[kind]
        if state["cash"] < s["cost"]:
            return False, f"تحتاج {s['cost']:,} عملة لحجز {s['name']}."
        state["cash"] -= s["cost"]
        new_id = max([m["id"] for m in state["mines"]] + [0]) + 1
        state["mines"].append({
            "id": new_id, "kind": kind, "stock": 0.0,
            "machines": 1, "workers": 4, "last": now(),
        })
        log_msg(f"⛏️ تم حجز [{s['name']}] رقم #{new_id} وبدأ الحفر.")
        return True, f"تم حجز {s['name']}! بدأ الإنتاج بمعدل {s['rate']} طن/دقيقة."

    # ── البورصة ──
    if t == "trade_stock":
        a_id, side = d.get("asset"), d.get("side")
        qty = _int(d, "qty", 1)
        if qty <= 0 or a_id not in C.ASSETS:
            return False, "بيانات الصفقة غير صالحة."
        p = state["prices"][a_id]
        tot = int(p * qty)
        if side == "buy":
            if state["cash"] < tot:
                return False, f"تحتاج {tot:,} عملة لتنفيذ أمر الشراء."
            state["cash"] -= tot
            state["holdings"][a_id] = state["holdings"].get(a_id, 0) + qty
            log_msg(f"شراء {qty} من {C.ASSETS[a_id]['name']} بقيمة {tot:,}.")
            return True, "تم تنفيذ الصفقة بالبورصة فوراً."
        if state["holdings"].get(a_id, 0) < qty:
            return False, "لا تملك هذه الكمية للبيع."
        state["holdings"][a_id] -= qty
        state["cash"] += tot
        state["stats"]["earned"] += tot
        log_msg(f"بيع {qty} من {C.ASSETS[a_id]['name']} بقيمة {tot:,}.")
        return True, "تم البيع وإيداع العائد في سيولتك."

    # ── السيارات ──
    if t == "buy_car":
        kind = d.get("car")
        if kind not in C.CAR_SPECS:
            return False, "الموديل غير متوفر بالوكالة."
        spec = C.CAR_SPECS[kind]
        if state["cash"] < spec["cost"]:
            return False, f"تحتاج {spec['cost']:,} عملة لشراء {spec['name']}."
        state["cash"] -= spec["cost"]
        new_id = max([c["id"] for c in state["cars"]] + [0]) + 1
        state["cars"].append({
            "id": new_id, "kind": kind, "value": spec["cost"],
            "rent_pool": 0, "last_rent": now(),
        })
        log_msg(f"انضم [{spec['name']}] إلى أسطولك رقم #{new_id}.")
        return True, f"تم شراء {spec['name']}! دخلها التأجيري {spec['rent']:,}/دقيقة."

    if t == "sell_car":
        cid = _int(d, "id")
        car = next((c for c in state["cars"] if c["id"] == cid), None)
        if not car:
            return False, "السيارة غير موجودة بالمرآب."
        val = int(car["value"])
        state["cash"] += val
        state["cars"] = [c for c in state["cars"] if c["id"] != cid]
        log_msg(f"بيع [{C.CAR_SPECS[car['kind']]['name']}] بمبلغ {val:,}.")
        return True, f"تم البيع بمبلغ {val:,} عملة (القيمة الحالية بعد الاستهلاك)."

    if t == "collect_car":
        cid = _int(d, "id")
        car = next((c for c in state["cars"] if c["id"] == cid), None)
        if not car:
            return False, "السيارة غير موجودة."
        amt = int(car.get("rent_pool", 0))
        if amt < C.MIN_COLLECT:
            return False, "دخل التأجير المجمع ضئيل، انتظر قليلاً."
        car["rent_pool"] = 0
        state["cash"] += amt
        state["stats"]["earned"] += amt
        log_msg(f"تحصيل أجور تأجير سيارة #{cid} بقيمة +{amt:,}.")
        return True, f"استلمت {amt:,} عملة من أسطول التأجير."

    # ── الجزر ──
    if t == "buy_island":
        kind = d.get("island")
        if kind not in C.ISLANDS:
            return False, "الجزيرة غير معروضة بالسوق."
        spec = C.ISLANDS[kind]
        if state["cash"] < spec["price"]:
            return False, f"تحتاج {spec['price']:,} عملة لامتلاك {spec['name']}."
        state["cash"] -= spec["price"]
        new_id = max([i["id"] for i in state["islands"]] + [0]) + 1
        state["islands"].append({
            "id": new_id, "kind": kind, "income_pool": 0, "last": now(),
        })
        log_msg(f"👑 أصبحت تملك [{spec['name']}] — دخل {spec['income']:,}/دقيقة.")
        return True, f"مبروك يا مالك الجزر! [{spec['name']}] تدفع {spec['income']:,}/دقيقة."

    if t == "collect_island":
        iid = _int(d, "id")
        isl = next((i for i in state["islands"] if i["id"] == iid), None)
        if not isl:
            return False, "الجزيرة غير موجودة."
        amt = int(isl.get("income_pool", 0))
        if amt < C.MIN_COLLECT:
            return False, "دخل الجزيرة المجمع ضئيل، انتظر قليلاً."
        isl["income_pool"] = 0
        state["cash"] += amt
        state["stats"]["earned"] += amt
        log_msg(f"تحصيل عائدات [{C.ISLANDS[isl['kind']]['name']}] بقيمة +{amt:,}.")
        return True, f"استلمت {amt:,} عملة من عائدات الجزيرة."

    # ── الجريمة ──
    if t == "commit_crime":
        c_id = d.get("crime")
        if c_id not in C.CRIMES:
            return False, "العملية غير صالحة."
        c = C.CRIMES[c_id]
        if random.random() < c["risk"]:
            fine = min(state["cash"], random.randint(6000, 22000))
            state["cash"] -= fine
            state["jail_until"] = now() + c["jail"]
            log_msg(f"🚨 داهمتك الشرطة أثناء [{c['name']}]! غرامة {fine:,} وسجن.")
            return False, f"🚔 حاصرتك المباحث! سجن {c['jail']} ثانية ومصادرة {fine:,} عملة."
        loot = random.randint(*c["reward"])
        state["cash"] += loot
        state["stats"]["stolen"] += loot
        log_msg(f"💰 نجاح عملية [{c['name']}] وحصد غنيمة +{loot:,}!")
        return True, f"هروب نظيف! كسبت {loot:,} كاش."

    # ── سرقة منافس ──
    if t == "rob_rival":
        rid = d.get("rival")
        if rid not in C.RIVALS:
            return False, "الهدف غير موجود."
        spec = C.RIVALS[rid]
        rival = next((r for r in state["rivals"] if r["id"] == rid), None)
        success_p = max(0.05, 0.80 - spec["guard"])
        if random.random() < success_p:
            loot = int(rival["net"] * spec["loot_pct"] * random.uniform(0.8, 1.2))
            rival["net"] = max(0, rival["net"] - loot)
            state["cash"] += loot
            state["stats"]["stolen"] += loot
            log_msg(f"🎯 سطو ناجح على {spec['emoji']} {spec['name']} — غنيمة {loot:,}!")
            return True, f"تسلل محكم! نهبت {loot:,} من خزنة {spec['name']}."
        fine = min(state["cash"], random.randint(8000, 30000))
        state["cash"] -= fine
        state["jail_until"] = now() + spec["jail"]
        log_msg(f"🚔 فشل السطو على {spec['name']}! سجن {spec['jail']} ثانية وغرامة {fine:,}.")
        return False, f"⚠️ حراس {spec['name']} أمسكوا بك! سجن {spec['jail']} ثانية وغرامة {fine:,}."

    # ── الحماية ──
    if t == "buy_security":
        cur = state.get("security", 0)
        if cur >= 5:
            return False, "حمايتك بالفعل في أعلى مستوى (حصن منيع)."
        nxt = cur + 1
        cost = C.SECURITY_COST[nxt]
        if state["cash"] < cost:
            return False, f"ترقية الحماية إلى «{C.SECURITY_NAMES[nxt]}» تكلف {cost:,}."
        state["cash"] -= cost
        state["security"] = nxt
        log_msg(f"🛡️ تم رفع الحماية إلى مستوى «{C.SECURITY_NAMES[nxt]}».")
        return True, f"خرجت حمايتك للمستوى: {C.SECURITY_NAMES[nxt]}."

    return False, "إجراء غير معروف."
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>RØGN EMPIRE — استوديو الاقتصاد 2.0</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800;900&display=swap" rel="stylesheet">
<script src="/three.min.js"></script>
<style>
:root{
  --bg:#04070b;--card:rgba(12,20,28,0.9);--border:rgba(226,196,126,0.22);
  --gold:#e2c47e;--gold2:#fde047;--green:#10b981;--red:#f43f5e;--cyan:#22d3ee;--text:#f8fafc;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font-family:Tajawal,sans-serif;background:var(--bg);color:var(--text);overflow-x:hidden;-webkit-tap-highlight-color:transparent}
button,input,select{font-family:inherit}
button{cursor:pointer;border:none;transition:transform .16s,box-shadow .16s,background .16s}
button:active{transform:scale(.95)}
::-webkit-scrollbar{height:6px;width:6px}
::-webkit-scrollbar-thumb{background:var(--border);border-radius:99px}

/* ═══ شاشة الاستوديو ═══ */
#splash{position:fixed;inset:0;z-index:500;background:radial-gradient(ellipse at 50% 30%,#0b1620,#04070b 70%);display:flex;flex-direction:column;align-items:center;justify-content:center;transition:opacity .8s,visibility .8s}
#splash.hide{opacity:0;visibility:hidden}
.logo-ring{width:150px;height:150px;border-radius:36px;position:relative;display:grid;place-items:center;
  background:linear-gradient(135deg,#fde047,#b45309);box-shadow:0 0 80px rgba(253,224,71,.35);animation:pulse 2.4s infinite}
@keyframes pulse{0%,100%{transform:scale(1);box-shadow:0 0 60px rgba(253,224,71,.25)}50%{transform:scale(1.06);box-shadow:0 0 110px rgba(253,224,71,.5)}}
.logo-ring span{font-size:74px;font-weight:900;color:#0f172a}
.splash-title{margin-top:26px;font-size:34px;font-weight:900;letter-spacing:2px;background:linear-gradient(90deg,#fde047,#e2c47e,#fde047);-webkit-background-clip:text;background-clip:text;color:transparent}
.splash-sub{color:#94a3b8;font-size:13px;letter-spacing:4px;margin-top:4px}
.splash-bar{width:250px;height:5px;background:#1e293b;border-radius:99px;margin-top:30px;overflow:hidden}
.splash-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#fde047,#b45309);transition:width .3s}
.splash-credits{position:absolute;bottom:26px;color:#64748b;font-size:11px;letter-spacing:1px;text-align:center;line-height:1.9}
.enter-btn{margin-top:26px;background:linear-gradient(135deg,#fde047,#b45309);color:#0f172a;font-weight:900;font-size:15px;padding:13px 44px;border-radius:14px;opacity:0;transform:translateY(14px);transition:.5s;box-shadow:0 10px 40px rgba(253,224,71,.3)}
.enter-btn.show{opacity:1;transform:none}

/* ═══ الهيكل ═══ */
#app{opacity:0;transition:opacity .9s}
#app.on{opacity:1}
.hud-top{position:fixed;top:0;left:0;right:0;z-index:50;background:linear-gradient(180deg,rgba(4,7,11,.96),rgba(4,7,11,.45),transparent);padding:12px 18px;display:flex;justify-content:space-between;align-items:center;pointer-events:none;gap:10px;flex-wrap:wrap}
.hud-top>*{pointer-events:auto}
.brand{display:flex;align-items:center;gap:10px}
.emblem{width:42px;height:42px;border-radius:12px;background:linear-gradient(135deg,#fde047,#b45309);color:#0f172a;display:grid;place-items:center;font-size:22px;font-weight:900;box-shadow:0 0 22px rgba(253,224,71,.3)}
.brand h1{margin:0;font-size:18px;letter-spacing:1px}
.brand small{color:var(--gold);font-size:10px;font-weight:700}
.stats-bar{display:flex;gap:6px;flex-wrap:wrap}
.stat-box{background:rgba(12,20,28,.85);backdrop-filter:blur(12px);border:1px solid var(--border);border-radius:12px;padding:5px 11px;font-size:10px;min-width:74px;text-align:center}
.stat-box span{color:#94a3b8;display:block}
.stat-box b{color:var(--gold2);font-size:14px;font-weight:900}
.stat-box.net b{color:var(--green)}

#canvasContainer{position:fixed;top:0;left:0;width:100vw;height:46vh;z-index:1;background:#020508}
.canvas-ctrls{position:absolute;bottom:12px;left:16px;z-index:10;display:flex;gap:6px}
.ctrl-btn{background:rgba(12,20,28,.85);backdrop-filter:blur(8px);border:1px solid var(--border);color:#fff;border-radius:8px;padding:6px 11px;font-size:12px;font-weight:700}

.game-scroll{position:relative;z-index:20;margin-top:44vh;background:linear-gradient(180deg,rgba(4,7,11,.97) 0%,var(--bg) 90px);border-top:1px solid var(--border);border-radius:26px 26px 0 0;min-height:56vh;padding:16px 14px 96px;box-shadow:0 -15px 40px rgba(0,0,0,.85)}
.tabs-bar{display:flex;gap:7px;overflow-x:auto;padding-bottom:12px;scrollbar-width:none}
.tab-btn{background:rgba(255,255,255,.03);color:#94a3b8;border:1px solid rgba(255,255,255,.08);border-radius:12px;padding:9px 14px;font-size:12.5px;font-weight:800;white-space:nowrap;transition:.2s}
.tab-btn.active{background:linear-gradient(135deg,rgba(253,224,71,.22),rgba(253,224,71,.06));color:var(--gold2);border-color:var(--gold)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px;margin-top:14px}
.card{background:var(--card);backdrop-filter:blur(16px);border:1px solid var(--border);border-radius:18px;padding:17px;position:relative;transition:transform .2s,box-shadow .2s,border-color .2s;animation:cardIn .4s backwards}
.card:hover{transform:translateY(-3px);border-color:var(--gold);box-shadow:0 12px 34px rgba(0,0,0,.5)}
@keyframes cardIn{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
.badge{padding:4px 9px;border-radius:20px;font-size:11px;font-weight:800;background:rgba(16,185,129,.15);color:var(--green);display:inline-block}
.badge.gold{background:rgba(253,224,71,.15);color:var(--gold2)}
.badge.red{background:rgba(244,63,94,.15);color:var(--red)}
.badge.cyan{background:rgba(34,211,238,.15);color:var(--cyan)}
.btn{background:#1e293b;color:#fff;border:1px solid var(--border);border-radius:12px;padding:11px 16px;font-weight:800;font-size:13px}
.btn.gold{background:linear-gradient(135deg,#fde047,#b45309);color:#0f172a;border:none;box-shadow:0 4px 20px rgba(253,224,71,.25)}
.btn.green{background:rgba(16,185,129,.18);color:var(--green);border-color:rgba(16,185,129,.35)}
.btn.red{background:rgba(244,63,94,.18);color:var(--red);border-color:rgba(244,63,94,.35)}
.btn.cyan{background:rgba(34,211,238,.15);color:var(--cyan);border-color:rgba(34,211,238,.3)}
.btn.small{padding:8px 12px;font-size:12px}
.btn:disabled{opacity:.45;cursor:not-allowed}
.input{width:100%;background:#020508;border:1px solid var(--border);border-radius:10px;padding:11px;color:#fff;margin:7px 0;font-size:14px;outline:none}
.input:focus{border-color:var(--gold)}
.sec-title{display:flex;justify-content:space-between;align-items:center;margin-bottom:4px}
.sec-title h2{margin:0;font-size:19px}
.muted{color:#94a3b8;font-size:12px}
.jail-alert{background:linear-gradient(90deg,#4c0519,#881337);border:2px solid var(--red);border-radius:18px;padding:15px;margin-bottom:14px;display:flex;justify-content:space-between;align-items:center;gap:10px;box-shadow:0 0 30px rgba(244,63,94,.3);animation:cardIn .4s}
.toast{position:fixed;bottom:24px;left:50%;transform:translate(-50%,140px);z-index:300;background:#fde047;color:#0f172a;padding:12px 22px;border-radius:14px;font-weight:900;font-size:14px;transition:transform .3s cubic-bezier(.18,.89,.32,1.28);box-shadow:0 15px 40px rgba(0,0,0,.8);text-align:center;max-width:92%;pointer-events:none}
.toast.show{transform:translate(-50%,0)}
.toast.bad{background:#f43f5e;color:#fff}
.sec-pips{display:flex;gap:5px;margin:10px 0}
.sec-pips i{width:26px;height:8px;border-radius:99px;background:#1e293b;transition:.3s}
.sec-pips i.on{background:linear-gradient(90deg,#10b981,#22d3ee);box-shadow:0 0 10px rgba(34,211,238,.5)}
.log-list{display:flex;flex-direction:column;gap:8px}
.log-item{background:#020508;border:1px solid rgba(255,255,255,.06);border-radius:12px;padding:10px 12px;font-size:12.5px;animation:cardIn .3s}
.log-item time{color:var(--gold);font-weight:800;margin-left:8px;font-size:11px}
.modal-bg{position:fixed;inset:0;z-index:400;background:rgba(2,5,8,.8);display:none;align-items:center;justify-content:center;padding:20px}
.modal-bg.show{display:flex}
.modal{background:var(--card);border:1px solid var(--border);border-radius:20px;padding:26px;max-width:440px;width:100%;animation:cardIn .35s}
.studio-tag{display:inline-flex;align-items:center;gap:8px;background:rgba(253,224,71,.1);border:1px solid var(--border);color:var(--gold2);border-radius:99px;padding:5px 12px;font-size:11px;font-weight:800;cursor:pointer}
</style>
</head>
<body>

<!-- ═══ شاشة الاستوديو ═══ -->
<div id="splash">
  <div class="logo-ring"><span>R</span></div>
  <div class="splash-title">RØGN EMPIRE</div>
  <div class="splash-sub">STUDIO · ECONOMY ENGINE 2.0</div>
  <div class="splash-bar"><i id="sbar"></i></div>
  <button class="enter-btn" id="enterBtn" onclick="enterGame()">🎮 دخول الإمبراطورية</button>
  <div class="splash-credits">
    RØGN STUDIO — فريق التصميم والتطوير<br>
    Lead Design · Economy · 3D · Backend · Balance<br>
    <span style="color:#475569">جميع الحقوق محفوظة © 2026</span>
  </div>
</div>

<div id="app">
  <div class="hud-top">
    <div class="brand">
      <div class="emblem">R</div>
      <div><h1>RØGN EMPIRE</h1><small>اقتصاد · عقارات · بورصة · جزر · منافسون</small></div>
    </div>
    <div class="stats-bar">
      <div class="stat-box"><span>كاش</span><b id="cashDisplay">0</b></div>
      <div class="stat-box"><span>البنك</span><b id="bankDisplay">0</b></div>
      <div class="stat-box net"><span>الثروة</span><b id="netDisplay">0</b></div>
      <div class="studio-tag" onclick="showStudio()">🎬 الاستوديو</div>
    </div>
  </div>

  <div id="canvasContainer">
    <div class="canvas-ctrls">
      <button class="ctrl-btn" onclick="zoomCam(1.18)">🔍 +</button>
      <button class="ctrl-btn" onclick="zoomCam(0.85)">🔍 −</button>
      <button class="ctrl-btn" onclick="rotateCity()">🔄 تدوير</button>
    </div>
  </div>

  <div class="game-scroll">
    <div class="tabs-bar">
      <button class="tab-btn active" onclick="switchTab('city')">🏛️ العقارات</button>
      <button class="tab-btn" onclick="switchTab('islands')">🏝️ الجزر</button>
      <button class="tab-btn" onclick="switchTab('cars')">🚗 السيارات</button>
      <button class="tab-btn" onclick="switchTab('mining')">⛏️ المناجم</button>
      <button class="tab-btn" onclick="switchTab('stocks')">📈 البورصة</button>
      <button class="tab-btn" onclick="switchTab('finance')">🏦 البنك</button>
      <button class="tab-btn" onclick="switchTab('rivals')">⚔️ المنافسون</button>
      <button class="tab-btn" onclick="switchTab('security')">🛡️ الحماية</button>
      <button class="tab-btn" onclick="switchTab('log')">📜 السجل</button>
    </div>
    <div id="tabContent"></div>
  </div>
</div>

<div class="toast" id="toast"></div>

<div class="modal-bg" id="studioModal" onclick="if(event.target===this)hideStudio()">
  <div class="modal">
    <h2 style="margin-top:0">🎬 RØGN STUDIO</h2>
    <p class="muted" style="line-height:1.9">استوديو تصميم وتطوير الألعاب الاقتصادية. الإصدار 2.0 — محرك اقتصاد حي مع عالم ثلاثي الأبعاد، منافسين متطورين، وأسطول تأجير.</p>
    <div style="display:flex;flex-direction:column;gap:8px;margin:16px 0">
      <div>🧠 <b>Lead Design</b> — أنظمة الاقتصاد والتوازن</div>
      <div>💻 <b>Backend</b> — خادم الحالة والمحاكاة الزمنية</div>
      <div>🧊 <b>3D Art</b> — مشهد المدينة والجزر والأساطيل</div>
      <div>📊 <b>Balance</b> — منحنيات النمو والاستهلاك</div>
    </div>
    <button class="btn gold" style="width:100%" onclick="hideStudio()">إغلاق</button>
  </div>
</div>

<script>
let CFG = null, S = null, NW = 0, curTab = 'city';

/* ─── الصوت ─── */
let actx = null;
function playSound(type){
  try{
    if(!actx) actx = new (window.AudioContext || window.webkitAudioContext)();
    if(actx.state === 'suspended') actx.resume();
    const o = actx.createOscillator(), g = actx.createGain();
    o.connect(g); g.connect(actx.destination);
    const t = actx.currentTime;
    if(type==='cash'){ o.frequency.setValueAtTime(620,t); o.frequency.exponentialRampToValueAtTime(1280,t+.16); g.gain.setValueAtTime(.22,t); g.gain.exponentialRampToValueAtTime(.01,t+.24); o.start(t); o.stop(t+.24); }
    else if(type==='build'){ o.frequency.setValueAtTime(130,t); o.frequency.linearRampToValueAtTime(300,t+.26); g.gain.setValueAtTime(.3,t); g.gain.linearRampToValueAtTime(.01,t+.32); o.start(t); o.stop(t+.32); }
    else if(type==='bad'){ o.frequency.setValueAtTime(300,t); o.frequency.linearRampToValueAtTime(120,t+.3); g.gain.setValueAtTime(.3,t); g.gain.linearRampToValueAtTime(.01,t+.34); o.start(t); o.stop(t+.34); }
    else if(type==='win'){ [523,659,784,1047].forEach((f,i)=>{ const oo=actx.createOscillator(), gg=actx.createGain(); oo.connect(gg); gg.connect(actx.destination); oo.frequency.value=f; gg.gain.setValueAtTime(.001,t+i*.09); gg.gain.linearRampToValueAtTime(.2,t+i*.09+.02); gg.gain.exponentialRampToValueAtTime(.01,t+i*.09+.4); oo.start(t+i*.09); oo.stop(t+i*.09+.42); }); }
  }catch(e){}
}

/* ═══ THREE.JS ═══ */
let scene, camera, renderer, cityGroup, islandGroup, carGroup;
let isDragging=false, prevMouseX=0, camZoom=11;

function init3D(){
  if(typeof THREE === 'undefined'){ console.warn('3D engine unavailable'); return; }
  const container = document.getElementById('canvasContainer');
  scene = new THREE.Scene();
  scene.background = new THREE.Color(0x04070b);
  scene.fog = new THREE.FogExp2(0x04070b, 0.035);
  const aspect = container.clientWidth / container.clientHeight;
  camera = new THREE.OrthographicCamera(-camZoom*aspect, camZoom*aspect, camZoom, -camZoom, 0.1, 1000);
  camera.position.set(18, 22, 18);
  camera.lookAt(0, 0, 0);
  renderer = new THREE.WebGLRenderer({antialias:true});
  renderer.setSize(container.clientWidth, container.clientHeight);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  container.appendChild(renderer.domElement);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x1e293b, 0.9));
  const dl = new THREE.DirectionalLight(0xfde047, 1.2);
  dl.position.set(12, 24, 10);
  scene.add(dl);
  const dl2 = new THREE.DirectionalLight(0x22d3ee, 0.5);
  dl2.position.set(-14, 10, -8);
  scene.add(dl2);

  cityGroup = new THREE.Group(); scene.add(cityGroup);
  islandGroup = new THREE.Group(); scene.add(islandGroup);
  carGroup = new THREE.Group(); scene.add(carGroup);

  const grid = new THREE.GridHelper(18, 9, 0xe2c47e, 0x1e293b);
  grid.position.y = -0.05;
  cityGroup.add(grid);

  // مياه حول المدينة
  const water = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({color:0x06202e, roughness:0.2, metalness:0.6}));
  water.rotation.x = -Math.PI/2; water.position.y = -0.12;
  scene.add(water);

  container.addEventListener('pointerdown', e => { isDragging = true; prevMouseX = e.clientX; });
  window.addEventListener('pointerup', () => isDragging = false);
  window.addEventListener('pointermove', e => {
    if(!isDragging) return;
    cityGroup.rotation.y += (e.clientX - prevMouseX) * 0.008;
    prevMouseX = e.clientX;
  });
  animate();
}

function zoomCam(f){
  camZoom = Math.max(6, Math.min(22, camZoom * f));
  const c = document.getElementById('canvasContainer');
  const a = c.clientWidth / c.clientHeight;
  camera.left = -camZoom*a; camera.right = camZoom*a; camera.top = camZoom; camera.bottom = -camZoom;
  camera.updateProjectionMatrix();
}
function rotateCity(){ if(cityGroup) cityGroup.rotation.y += Math.PI/4; }

const TIER_STYLE = {1:{h:1.0,c:0x38bdf8}, 2:{h:2.4,c:0x818cf8}, 3:{h:3.8,c:0xf59e0b}, 4:{h:6.2,c:0x10b981}};

function clearGroup(g){ while(g.children.length) g.remove(g.children[0]); }

function update3D(){
  if(typeof THREE === 'undefined' || !cityGroup || !S) return;
  // نحتفظ بالشبكة (أول عنصر) ونعيد رسم الأبنية
  while(cityGroup.children.length > 1) cityGroup.remove(cityGroup.children[cityGroup.children.length-1]);

  S.lands.forEach(l => {
    const coords = [[-1,-1],[0,-1],[1,-1],[-1,0],[0,0],[1,0],[-1,1],[0,1],[1,1]][l.grid_idx % 9];
    const plot = new THREE.Group();
    plot.position.set(coords[0]*3.9, 0, coords[1]*3.9);
    const base = new THREE.Mesh(new THREE.BoxGeometry(3.0,0.18,3.0),
      new THREE.MeshStandardMaterial({color: l.building?0x1e293b:0x0f172a, roughness:.5, metalness:.3}));
    plot.add(base);
    if(l.building){
      const st = TIER_STYLE[CFG.buildings[l.building].tier];
      const b = new THREE.Mesh(new THREE.BoxGeometry(2.1, st.h, 2.1),
        new THREE.MeshStandardMaterial({color:st.c, roughness:.25, metalness:.85}));
      b.position.y = st.h/2 + 0.09;
      plot.add(b);
      const win = new THREE.Mesh(new THREE.BoxGeometry(2.2, st.h*0.7, 2.2),
        new THREE.MeshStandardMaterial({color:0xfde047, emissive:0x8a6d1f, roughness:.4, metalness:.2, transparent:true, opacity:.5}));
      win.position.y = st.h/2 + 0.09;
      plot.add(win);
      const beacon = new THREE.Mesh(new THREE.SphereGeometry(0.16,8,8), new THREE.MeshBasicMaterial({color:0xf43f5e}));
      beacon.position.y = st.h + 0.24;
      plot.add(beacon);
    }
    cityGroup.add(plot);
  });

  // الجزر
  clearGroup(islandGroup);
  S.islands.forEach((isl, i) => {
    const g = new THREE.Group();
    const x = 16 + (i%3)*6, z = -10 - Math.floor(i/3)*6;
    g.position.set(x, 0.2, z);
    const sand = new THREE.Mesh(new THREE.CylinderGeometry(2.4, 2.7, 0.5, 12),
      new THREE.MeshStandardMaterial({color:0xe8d9a8, roughness:.9}));
    g.add(sand);
    const grass = new THREE.Mesh(new THREE.CylinderGeometry(1.8, 2.0, 0.4, 12),
      new THREE.MeshStandardMaterial({color:0x10b981, roughness:.8}));
    grass.position.y = 0.4; g.add(grass);
    const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.12,0.16,1.4,6),
      new THREE.MeshStandardMaterial({color:0x92400e}));
    trunk.position.y = 1.2; g.add(trunk);
    const top = new THREE.Mesh(new THREE.ConeGeometry(0.9, 0.9, 8),
      new THREE.MeshStandardMaterial({color:0x22c55e}));
    top.position.y = 2.2; g.add(top);
    islandGroup.add(g);
  });

  // السيارات
  clearGroup(carGroup);
  S.cars.forEach((c, i) => {
    const g = new THREE.Group();
    const x = -8 + (i%5)*3.4, z = 8 + Math.floor(i/5)*2.4;
    g.position.set(x, 0.35, z);
    const colors = {family:0x94a3b8, sport:0xf43f5e, super:0xfde047, hyper:0x22d3ee};
    const body = new THREE.Mesh(new THREE.BoxGeometry(1.7,0.45,0.85),
      new THREE.MeshStandardMaterial({color:colors[c.kind]||0x94a3b8, roughness:.3, metalness:.7}));
    g.add(body);
    const cabin = new THREE.Mesh(new THREE.BoxGeometry(0.9,0.35,0.7),
      new THREE.MeshStandardMaterial({color:0x0f172a, roughness:.2, metalness:.8}));
    cabin.position.set(-0.1,0.35,0); g.add(cabin);
    carGroup.add(g);
  });
}

function animate(){
  requestAnimationFrame(animate);
  if(cityGroup && !isDragging) cityGroup.rotation.y += 0.0009;
  if(renderer && scene && camera) renderer.render(scene, camera);
}
window.addEventListener('resize', () => {
  const c = document.getElementById('canvasContainer');
  if(!c || !camera || !renderer) return;
  const a = c.clientWidth / c.clientHeight;
  camera.left = -camZoom*a; camera.right = camZoom*a; camera.top = camZoom; camera.bottom = -camZoom;
  camera.updateProjectionMatrix();
  renderer.setSize(c.clientWidth, c.clientHeight);
});

/* ═══ الواجهة والمنطق ═══ */
const fmt = n => Number(n||0).toLocaleString('en-US');
const money = n => fmt(Math.floor(n)) + ' $';

function countUp(id, to, prefix=''){
  const el = document.getElementById(id);
  const from = parseInt((el.innerText||'0').replace(/[^\d-]/g,''))||0;
  const start = performance.now(), dur = 600;
  function step(ts){
    const p = Math.min(1,(ts-start)/dur), e = 1-Math.pow(1-p,3);
    el.innerText = prefix + fmt(Math.round(from + (to-from)*e));
    if(p<1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}

function toast(msg, bad=false){
  const t = document.getElementById('toast');
  t.innerText = msg;
  t.className = 'toast show' + (bad?' bad':'');
  clearTimeout(t.timer);
  t.timer = setTimeout(() => t.className = 'toast', 3000);
}

async function act(payload, silent=false){
  try{
    const res = await fetch('/api/act', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(payload)});
    const d = await res.json();
    if(d.state){ S = d.state; NW = d.net_worth; update3D(); }
    render();
    if(!silent) toast(d.msg, !d.ok);
    if(d.ok){ playSound(payload.type.includes('build') ? 'build' : (payload.type.includes('rob')||payload.type.includes('crime')) ? 'win' : 'cash'); }
    else playSound('bad');
  }catch(e){ toast('تعذر الاتصال بالخادم!', true); }
}

async function fetchState(){
  try{
    const res = await fetch('/api/state');
    const d = await res.json();
    S = d.state; NW = d.net_worth; update3D(); render();
  }catch(e){}
}

function switchTab(t){
  curTab = t;
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.toggle('active', b.getAttribute('onclick').includes("'"+t+"'")));
  render();
}

function render(){
  if(!S || !CFG) return;
  countUp('cashDisplay', S.cash);
  document.getElementById('bankDisplay').innerText = money(S.bank);
  document.getElementById('netDisplay').innerText = money(NW);

  const view = document.getElementById('tabContent');
  let html = '';
  const jailSec = Math.max(0, Math.ceil(S.jail_until - Date.now()/1000));
  if(jailSec > 0){
    html += `<div class="jail-alert">
      <div><b style="font-size:16px">🚔 أنت قيد الاحتجاز لدى المباحث!</b>
      <div class="muted" style="color:#fecdd3;margin-top:3px">متبقي: <b>${jailSec} ثانية</b> — جميع أملاكك معلقة.</div></div>
      <button class="btn gold" onclick="act({type:'bail'})">كفالة ${fmt(CFG.bail_cost)} $</button></div>`;
  }
  const fn = {city:renderCity, islands:renderIslands, cars:renderCars, mining:renderMining,
              stocks:renderStocks, finance:renderFinance, rivals:renderRivals,
              security:renderSecurity, log:renderLog}[curTab];
  if(fn) html += fn();
  view.innerHTML = html;
}

/* ─── العقارات ─── */
function renderCity(){
  const lands = S.lands.map(l => {
    const dist = CFG.districts[l.district];
    const b = l.building ? CFG.buildings[l.building] : null;
    return `<div class="card">
      <div class="sec-title">
        <div><span class="badge gold">${dist.name}</span><h3 style="margin:7px 0 3px">صك عقار #${l.id}</h3></div>
        <span class="badge">${b?'مشروع مشيد 3D':'أرض فضاء'}</span>
      </div>
      <p class="muted">${b ? b.name+' — '+b.desc : 'صك أرض جاهز للبناء والتجسيد في المشهد ثلاثي الأبعاد.'}</p>
      ${b ? `
        <div style="background:#020508;padding:12px;border-radius:12px;margin:12px 0;border:1px solid rgba(16,185,129,.25)">
          <div class="muted">إيجار مجمع بالخزنة:</div>
          <b style="color:var(--green);font-size:22px">${money(l.rent_pool)}</b>
          <div class="muted" style="margin-top:3px">التدفق: ${fmt(b.rent)} $ / دقيقة</div>
        </div>
        <button class="btn green" style="width:100%" onclick="act({type:'collect_rent',land_id:${l.id}})">💰 سحب الإيجارات</button>
      ` : `
        <select class="input" id="bldg-${l.id}">
          ${Object.keys(CFG.buildings).map(k=>`<option value="${k}">${CFG.buildings[k].name} (${fmt(CFG.buildings[k].cost)} $)</option>`).join('')}
        </select>
        <button class="btn gold" style="width:100%" onclick="act({type:'build_property',land_id:${l.id},building:document.getElementById('bldg-${l.id}').value})">🏗️ بناء وتجسيد 3D</button>
      `}
    </div>`;
  }).join('');

  return `
  <div class="sec-title"><div><h2>🏛️ صكوك الأراضي والعقارات</h2><p class="muted" style="margin:2px 0 0">الأبنية ترتفع فورياً في المشهد ثلاثي الأبعاد بالأعلى.</p></div>
  <span class="badge gold">${S.lands.length} صك</span></div>
  <div class="grid">${lands}</div>
  <h3 style="margin:26px 0 6px">🛒 شراء صك جديد</h3>
  <div class="grid">${Object.keys(CFG.districts).map(k=>`
    <div class="card"><h3>${CFG.districts[k].name}</h3>
      <div style="font-size:21px;color:var(--gold2);font-weight:900;margin:9px 0">${money(CFG.districts[k].land_price)}</div>
      <button class="btn gold" style="width:100%" onclick="act({type:'buy_land',district:'${k}'})">شراء الصك</button>
    </div>`).join('')}</div>`;
}

/* ─── الجزر ─── */
function renderIslands(){
  const owned = S.islands.length ? `<div class="grid">${S.islands.map(i=>{
    const sp = CFG.islands[i.kind];
    return `<div class="card"><div class="sec-title"><h3>🏝️ ${sp.name}</h3><span class="badge cyan">جزيرة مملوكة</span></div>
      <p class="muted">${sp.desc}</p>
      <div style="background:#020508;padding:12px;border-radius:12px;margin:12px 0;border:1px solid rgba(34,211,238,.25)">
        <div class="muted">عائد مجمع:</div><b style="color:var(--cyan);font-size:22px">${money(i.income_pool)}</b>
        <div class="muted" style="margin-top:3px">الدخل: ${fmt(sp.income)} $ / دقيقة</div></div>
      <button class="btn cyan" style="width:100%" onclick="act({type:'collect_island',id:${i.id}})">💎 تحصيل العائدات</button></div>`;
  }).join('')}</div>` : '<p class="muted">لا تملك أي جزيرة بعد — ابدأ بجزيرة النخيل.</p>';

  return `<div class="sec-title"><div><h2>🏝️ الجزر والممالك الخاصة</h2><p class="muted" style="margin:2px 0 0">تظهر جزرك في المشهد ثلاثي الأبعاد بجانب المدينة.</p></div></div>
  ${owned}
  <h3 style="margin:26px 0 6px">🗺️ سوق الجزر</h3>
  <div class="grid">${Object.keys(CFG.islands).map(k=>{const sp=CFG.islands[k];return `
    <div class="card"><h3>🏝️ ${sp.name}</h3><p class="muted">${sp.desc}</p>
      <div style="font-size:21px;color:var(--cyan);font-weight:900;margin:9px 0">${money(sp.price)}</div>
      <div class="muted" style="margin-bottom:10px">الدخل: ${fmt(sp.income)} $ / دقيقة</div>
      <button class="btn cyan" style="width:100%" onclick="act({type:'buy_island',island:'${k}'})">👑 امتلك الجزيرة</button></div>`;}).join('')}</div>`;
}

/* ─── السيارات ─── */
function renderCars(){
  const fleet = S.cars.length ? `<div class="grid">${S.cars.map(c=>{
    const sp = CFG.cars[c.kind];
    const dep = Math.round((1 - c.value/sp.cost)*100);
    return `<div class="card"><div class="sec-title"><h3>🚗 ${sp.name}</h3><span class="badge">#${c.id}</span></div>
      <p class="muted">${sp.desc}</p>
      <div style="display:flex;gap:14px;margin:12px 0;font-size:12px">
        <div>القيمة الحالية:<br><b style="color:var(--gold2);font-size:17px">${money(c.value)}</b></div>
        <div>دخل التأجير:<br><b style="color:var(--green);font-size:17px">${fmt(sp.rent)} $/د</b></div>
        <div>استهلاك:<br><b style="color:var(--red)">${dep}%</b></div>
      </div>
      <div style="background:#020508;padding:10px;border-radius:10px;margin-bottom:10px"><span class="muted">إيجار مجمع:</span> <b style="color:var(--green)">${money(c.rent_pool)}</b></div>
      <div style="display:flex;gap:8px">
        <button class="btn green small" style="flex:1" onclick="act({type:'collect_car',id:${c.id}})">تحصيل</button>
        <button class="btn red small" style="flex:1" onclick="act({type:'sell_car',id:${c.id}})">بيع ${money(c.value)}</button>
      </div></div>`;}).join('')}</div>` : '<p class="muted">مرآبك فارغ — اشترِ أول سيارة وابدأ أسطول تأجير.</p>';

  return `<div class="sec-title"><div><h2>🚗 الوكالة وأسطول التأجير</h2><p class="muted" style="margin:2px 0 0">كل سيارة تولّد دخلاً بالدقيقة وتفقد قيمتها مع الزمن — بِعها قبل الأكثار.</p></div></div>
  ${fleet}
  <h3 style="margin:26px 0 6px">🏪 الوكالة</h3>
  <div class="grid">${Object.keys(CFG.cars).map(k=>{const sp=CFG.cars[k];return `
    <div class="card"><h3>🚗 ${sp.name}</h3><p class="muted">${sp.desc}</p>
      <div style="font-size:21px;color:var(--gold2);font-weight:900;margin:9px 0">${money(sp.cost)}</div>
      <div class="muted" style="margin-bottom:10px">دخل التأجير: ${fmt(sp.rent)} $ / دقيقة · حد الاستهلاك ${Math.round(sp.floor*100)}%</div>
      <button class="btn gold" style="width:100%" onclick="act({type:'buy_car',car:'${k}'})">شراء</button></div>`;}).join('')}</div>`;
}

/* ─── المناجم ─── */
function renderMining(){
  return `<div class="sec-title"><div><h2>⛏️ المناجم وخطوط الاستخراج</h2></div></div>
  <div class="grid">${S.mines.map(m=>{const s=CFG.mines[m.kind];return `
    <div class="card"><h3>⛏️ ${s.name} #${m.id}</h3>
      <div style="background:#020508;padding:12px;border-radius:12px;margin:10px 0">
        <div style="display:flex;justify-content:space-between;font-size:12px"><span class="muted">الخام بالمستودع</span><b>${fmt(Math.floor(m.stock))} / ${fmt(s.cap)} طن</b></div>
        <div class="muted" style="margin-top:5px">الحفارات: ${m.machines} | العمال: ${m.workers}</div></div>
      <div style="display:flex;gap:6px">
        <button class="btn green small" style="flex:1" onclick="act({type:'mine_upgrade',id:${m.id},up:'sell_ore'})">بيع الخام</button>
        <button class="btn small" onclick="act({type:'mine_upgrade',id:${m.id},up:'machine'})">+حفارة</button>
        <button class="btn small" onclick="act({type:'mine_upgrade',id:${m.id},up:'workers'})">+عمال</button>
      </div></div>`;}).join('')}</div>
  <h3 style="margin:26px 0 6px">🗺️ حجز مناجم جديدة</h3>
  <div class="grid">${Object.keys(CFG.mines).map(k=>{const s=CFG.mines[k];const owned=S.mines.some(m=>m.kind===k);return `
    <div class="card"><h3>⛏️ ${s.name}</h3>
      <div style="font-size:20px;color:var(--gold2);font-weight:900;margin:9px 0">${money(s.cost)}</div>
      <div class="muted" style="margin-bottom:10px">المعدل: ${s.rate} طن/دقيقة للحفارة · السعة ${fmt(s.cap)}</div>
      ${owned?'<span class="badge">تملك هذا المنجم</span>':`<button class="btn gold" style="width:100%" onclick="buyMine('${k}')">حجز منجم</button>`}
    </div>`;}).join('')}</div>`;
}

/* شراء منجم (ميزة إضافية عبر نوع إجراء جديد) */
async function buyMine(kind){
  // نستخدم إجراء عام: mine_buy
  const res = await fetch('/api/act',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({type:'mine_buy',kind})});
  const d = await res.json();
  if(d.state){S=d.state;NW=d.net_worth;update3D();}
  render(); toast(d.msg,!d.ok); if(d.ok) playSound('build'); else playSound('bad');
}

/* ─── البورصة ─── */
function sparkline(data, w=260, h=56, color='#10b981'){
  if(!data || data.length < 2) return '';
  const min = Math.min(...data), max = Math.max(...data), rng = (max-min)||1;
  const pts = data.map((v,i)=>`${(i/(data.length-1))*w},${h - ((v-min)/rng)*(h-8) - 4}`);
  const up = data[data.length-1] >= data[0];
  const col = color || (up ? '#10b981' : '#f43f5e');
  return `<svg width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" style="width:100%;height:auto;background:#020508;border-radius:10px">
    <defs><linearGradient id="g${color.replace('#','')}${data.length}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="${col}" stop-opacity=".35"/><stop offset="100%" stop-color="${col}" stop-opacity="0"/></linearGradient></defs>
    <polyline points="${pts.join(' ')}" fill="none" stroke="${col}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>
    <polygon points="0,${h} ${pts.join(' ')} ${w},${h}" fill="url(#g${col.replace('#','')}${data.length})"/>
  </svg>`;
}

function renderStocks(){
  return `<div class="sec-title"><div><h2>📈 شاشة التداول المركزية</h2><p class="muted" style="margin:2px 0 0">الأسعار تنبض كل 3 ثوانٍ — اشترِ عند الانخفاض وبِع عند الذروة.</p></div></div>
  <div class="grid">${Object.keys(CFG.assets).map(k=>{
    const a=CFG.assets[k], price=S.prices[k], hist=S.history[k]||[];
    const owned=S.holdings[k]||0;
    const prev=hist.length>1?hist[hist.length-2]:price;
    const chg=prev?((price-prev)/prev*100):0;
    const col = chg>=0 ? '#10b981' : '#f43f5e';
    return `<div class="card">
      <div class="sec-title"><div><h3 style="margin:0">${a.name}</h3><small style="color:var(--gold)">${a.symbol}</small></div>
        <div style="text-align:left"><div style="font-size:22px;font-weight:900;color:var(--gold2)">${fmt(price)} $</div>
        <div style="font-size:12px;color:${col};font-weight:800">${chg>=0?'▲':'▼'} ${Math.abs(chg).toFixed(2)}%</div></div></div>
      ${sparkline(hist, 260, 56, col)}
      <div class="muted" style="margin:10px 0">محفظتك: <b>${fmt(owned)}</b> حصة · القيمة: <b style="color:var(--gold2)">${money(owned*price)}</b></div>
      <div style="display:flex;gap:8px">
        <input class="input" style="margin:0;width:80px" type="number" value="1" min="1" id="stk-${k}">
        <button class="btn gold" style="flex:1" onclick="act({type:'trade_stock',asset:'${k}',side:'buy',qty:document.getElementById('stk-${k}').value})">شراء</button>
        <button class="btn" style="flex:1" onclick="act({type:'trade_stock',asset:'${k}',side:'sell',qty:document.getElementById('stk-${k}').value})">بيع</button>
      </div></div>`;}).join('')}</div>`;
}

/* ─── البنك ─── */
function renderFinance(){
  return `<div class="sec-title"><div><h2>🏦 الخزينة والتمويلات</h2></div></div>
  <div class="grid">
    <div class="card"><h3>🏦 إيداع وسحب</h3>
      <input class="input" type="number" id="bankAmt" placeholder="أدخل المبلغ...">
      <div style="display:flex;gap:8px;margin-top:8px">
        <button class="btn gold" style="flex:1" onclick="act({type:'bank_op',mode:'in',amt:document.getElementById('bankAmt').value})">إيداع</button>
        <button class="btn" style="flex:1" onclick="act({type:'bank_op',mode:'out',amt:document.getElementById('bankAmt').value})">سحب</button>
      </div></div>
    <div class="card"><h3>📋 القروض <span class="muted">(فائدة 18%)</span></h3>
      ${S.loan>0?`
        <div style="background:#4c0519;padding:14px;border-radius:12px;margin-bottom:12px;border:1px solid var(--red)">
          <div class="muted" style="color:#fecdd3">الدين القائم:</div><b style="font-size:24px">${money(S.loan)}</b></div>
        <button class="btn green" style="width:100%" onclick="act({type:'pay_loan'})">سداد الدين بالكامل</button>
      `:`
        <div style="display:flex;flex-direction:column;gap:8px">
          <button class="btn" onclick="act({type:'take_loan',amt:150000})">قرض تأسيسي 150,000 $</button>
          <button class="btn gold" onclick="act({type:'take_loan',amt:500000})">تمويل عقاري 500,000 $</button>
          <button class="btn gold" onclick="act({type:'take_loan',amt:1500000})">قرض توسعة 1,500,000 $</button>
        </div>`}
    </div>
  </div>
  <h3 style="margin:24px 0 6px">📊 إحصائيات إمبراطوريتك</h3>
  <div class="grid">
    <div class="card"><h3>💰 إجمالي المكتسب</h3><div style="font-size:24px;color:var(--green);font-weight:900">${money(S.stats.earned)}</div></div>
    <div class="card"><h3>🎯 إجمالي المسروقات</h3><div style="font-size:24px;color:var(--gold2);font-weight:900">${money(S.stats.stolen)}</div></div>
    <div class="card"><h3>📉 خسائر السطو عليك</h3><div style="font-size:24px;color:var(--red);font-weight:900">${money(S.stats.lost)}</div></div>
  </div>`;
}

/* ─── المنافسون ─── */
function renderRivals(){
  return `<div class="sec-title"><div><h2>⚔️ المنافسون والسوق السوداء</h2><p class="muted" style="margin:2px 0 0">ثرواتهم تنمو مع الزمن. انصب عليهم أو احمِ نفسك منهم.</p></div></div>
  <div class="grid">
    <div class="card" style="border-color:rgba(244,63,94,.3)">
      <h3>🔫 عمليات تقليدية</h3>
      ${Object.keys(CFG.crimes).map(k=>{const c=CFG.crimes[k];return `
        <div style="display:flex;justify-content:space-between;align-items:center;padding:9px 0;border-bottom:1px solid rgba(255,255,255,.05)">
          <div><b>${c.name}</b><div class="muted">الغنيمة ${fmt(c.reward[0])} - ${fmt(c.reward[1])} $ · خطر ${Math.round(c.risk*100)}%</div></div>
          <button class="btn red small" onclick="act({type:'commit_crime',crime:'${k}'})">تنفيذ</button>
        </div>`;}).join('')}
    </div>
  </div>
  <h3 style="margin:26px 0 6px">🎯 أهداف السطو (منافسون لاعبون)</h3>
  <div class="grid">${S.rivals.map(r=>{
    const sp=CFG.rivals[r.id];
    const risk=Math.round((1-Math.max(0.05,0.80-sp.guard))*100);
    const loot=Math.round(r.net*sp.loot_pct);
    return `<div class="card">
      <div class="sec-title"><h3 style="margin:0">${sp.emoji} ${sp.name}</h3><span class="badge red">حراسة ${Math.round(sp.guard*100)}%</span></div>
      <div style="display:flex;gap:16px;margin:12px 0;font-size:12px">
        <div>ثروته:<br><b style="color:var(--gold2);font-size:18px">${money(r.net)}</b></div>
        <div>غنيمة محتملة:<br><b style="color:var(--green);font-size:18px">${money(loot)}</b></div>
        <div>خطر الفشل:<br><b style="color:var(--red);font-size:18px">${risk}%</b></div>
      </div>
      <button class="btn red" style="width:100%" onclick="act({type:'rob_rival',rival:'${r.id}'})">🎯 انهجم على خزنته</button>
    </div>`;}).join('')}</div>`;
}

/* ─── الحماية ─── */
function renderSecurity(){
  const lvl = S.security||0;
  const next = lvl<5 ? CFG.security_cost[lvl+1] : null;
  return `<div class="sec-title"><div><h2>🛡️ الحماية وحراسة الأموال</h2><p class="muted" style="margin:2px 0 0">المنافسون يهاجمونك دورياً — الحماية تصدّهم وتمنع خسائرك.</p></div></div>
  <div class="card" style="text-align:center;padding:28px">
    <div style="font-size:14px" class="muted">المستوى الحالي</div>
    <div style="font-size:26px;font-weight:900;margin:8px 0">${lvl} / 5 — ${CFG.security_names[lvl]}</div>
    <div class="sec-pips" style="justify-content:center">${[1,2,3,4,5].map(i=>`<i class="${i<=lvl?'on':''}"></i>`).join('')}</div>
    ${next?`<button class="btn gold" style="margin-top:14px" onclick="act({type:'buy_security'})">ترقية إلى «${CFG.security_names[lvl+1]}» — ${money(next)}</button>`
      :`<div class="badge gold" style="margin-top:14px">🏰 حصنك في أعلى مستوى</div>`}
  </div>
  <div class="grid" style="margin-top:16px">
    ${Object.keys(CFG.security_names).map(k=>`<div class="card" style="${k==lvl?'border-color:var(--gold)':''}">
      <div class="sec-title"><b>مستوى ${k}</b>${k==lvl?'<span class="badge gold">الحالي</span>':''}</div>
      <div style="font-size:15px;font-weight:800;margin:6px 0">${CFG.security_names[k]}</div>
      <div class="muted">${k==0?'لا حماية — أنت عرضة لهجوم المنافسين حتى وأنت نائم.':'احتمال صد الهجوم: '+Math.round(Math.min(0.95,0.5+k*0.09)*100)+'%'}</div>
      ${k>0?`<div class="muted" style="margin-top:6px">التكلفة: ${money(CFG.security_cost[k])}</div>`:''}
    </div>`).join('')}
  </div>`;
}

/* ─── السجل ─── */
function renderLog(){
  return `<div class="sec-title"><div><h2>📜 سجل الإمبراطورية</h2></div></div>
  <div class="log-list">${(S.logs||[]).map(l=>`<div class="log-item"><time>${l[0]}</time>${l[1]}</div>`).join('')}</div>`;
}

/* ─── الاستوديو ─── */
function showStudio(){ document.getElementById('studioModal').classList.add('show'); }
function hideStudio(){ document.getElementById('studioModal').classList.remove('show'); }

/* ─── الإقلاع ─── */
function bootProgress(p){ document.getElementById('sbar').style.width = p+'%'; }

async function boot(){
  bootProgress(15);
  try{
    const r = await fetch('/api/config');
    CFG = await r.json();
  }catch(e){}
  bootProgress(45);
  await fetchState();
  bootProgress(78);
  try{ init3D(); }catch(e){ console.warn('3D init skipped:', e); }
  bootProgress(100);
  setTimeout(()=>document.getElementById('enterBtn').classList.add('show'), 350);
}

function enterGame(){
  document.getElementById('splash').classList.add('hide');
  document.getElementById('app').classList.add('on');
  playSound('win');
  fetchState();
}

window.addEventListener('DOMContentLoaded', boot);
</script>
</body>
</html>
