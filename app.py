# LEE SPICE - FINAL - YOUR NUMBER 0782619094 - SINGLE FILE
from flask import Flask, render_template_string, request, redirect, session, url_for
import urllib.parse, json, os, base64

app = Flask(__name__)
app.secret_key = "leespice-secret-123"
PHONE = "263782619094"
DATA_FILE = "products.json"
TRASH_FILE = "trash.json"
PASS_FILE = "admin.json"
UPLOAD_FOLDER = "static"
ALLOWED = {"png","jpg","jpeg","webp","gif"}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

if not os.path.exists(PASS_FILE):
    json.dump({"password": "lee123"}, open(PASS_FILE, "w"))
def get_password():
    return json.load(open(PASS_FILE)).get("password", "lee123")
def set_password(n):
    json.dump({"password": n}, open(PASS_FILE, "w"))

if not os.path.exists(DATA_FILE):
    default = [
        {"id": 1, "name": "Curry Powder", "cat": "Spices", "price": 2, "old": 3, "img": "🍛", "desc": "500g - Rich flavour, perfect for stew", "stock": "In Stock"},
        {"id": 2, "name": "Paprika", "cat": "Spices", "price": 2, "old": 3, "img": "🌶️", "desc": "500g - Sweet & Smoky", "stock": "In Stock"},
        {"id": 3, "name": "Pilipili / Chilli Powder", "cat": "Spices", "price": 2, "old": 3, "img": "🔥", "desc": "500g - Extra Hot", "stock": "In Stock"},
        {"id": 4, "name": "Turmeric", "cat": "Spices", "price": 3, "old": 4, "img": "🟡", "desc": "500g - Healthy, Golden", "stock": "In Stock"},
        {"id": 5, "name": "Mixed Spice - Rajah", "cat": "Seasoning", "price": 3, "old": 4, "img": "🧂", "desc": "500g - All in One", "stock": "In Stock"},
        {"id": 6, "name": "Chicken Spice", "cat": "Seasoning", "price": 3, "old": 4, "img": "🍗", "desc": "500g - For Chicken & Chips", "stock": "In Stock"},
        {"id": 7, "name": "Beef / Steak Spice", "cat": "Seasoning", "price": 3, "old": 4, "img": "🥩", "desc": "500g - For Braai & Steak", "stock": "In Stock"},
        {"id": 8, "name": "Garlic Powder", "cat": "Seasoning", "price": 3, "old": 5, "img": "🧄", "desc": "500g - Strong Garlic Taste", "stock": "In Stock"},
    ]
    json.dump(default, open(DATA_FILE, "w"))
if not os.path.exists(TRASH_FILE):
    json.dump([], open(TRASH_FILE, "w"))
def load_products(): return json.load(open(DATA_FILE))
def save_products(d): json.dump(d, open(DATA_FILE, "w"))
def load_trash():
    try: return json.load(open(TRASH_FILE))
    except: return []
def save_trash(d): json.dump(d, open(TRASH_FILE, "w"))
def clean_price(raw):
    try:
        s = str(raw).replace("$","").replace(",","").replace(" ","").strip()
        return float(s) if s else 0
    except: return 0
def is_photo(p):
    img = p.get("img","")
    return img.startswith("data:image") or img.endswith((".jpg",".jpeg",".png",".webp",".gif"))
def img_src(p):
    img = p.get("img","")
    if img.startswith("data:image"): return img
    if img.endswith((".jpg",".jpeg",".png",".webp",".gif")): return "/static/" + img
    return img

HOME_HTML = """
<!DOCTYPE html><html><head><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>LEE SPICE - Best Spices in Harare</title>
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:Arial}
body{background:#FFF8F0}
.header{background:linear-gradient(to right,#7C2D12,#DC2626);color:white;text-align:center;padding:28px 10px}
.header h1{font-size:32px;letter-spacing:1px} .header h1 span{color:#FACC15}
.header p{font-size:13px;margin-top:6px;opacity:.9}
.nav{background:white;text-align:center;padding:12px;position:sticky;top:0;box-shadow:0 1px 5px rgba(0,0,0,.1);z-index:20}
.nav a{color:#7C2D12;text-decoration:none;font-weight:bold;margin:0 10px;font-size:13px}
.hero{background:#111827;color:white;text-align:center;padding:30px 15px}
.hero h2{font-size:22px} .hero h2 span{color:#FACC15}
.hero p{font-size:14px;margin:10px 0 18px;opacity:.85}
.btn-green{background:#22c55e;color:white;padding:11px 22px;border-radius:25px;text-decoration:none;font-weight:bold;font-size:14px;display:inline-block}
.btn-red{background:#DC2626;color:white;padding:9px 18px;border-radius:20px;text-decoration:none;font-size:13px;display:inline-block}
.cat-title{padding:20px 15px 5px;font-size:20px;color:#7C2D12}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:12px}
.card{background:white;border-radius:14px;padding:16px 10px;text-align:center;box-shadow:0 2px 8px rgba(0,0,0,.07)}
.card img{width:100%;height:150px;object-fit:cover;border-radius:10px;cursor:pointer}
.img{font-size:45px} .badge{background:#FEF3C7;color:#92400E;font-size:11px;padding:3px 8px;border-radius:10px;font-weight:bold}
.card h3{font-size:15px;margin:10px 0 6px} .card p{font-size:12px;color:#666;margin-bottom:8px}
.price{margin-bottom:10px} .price s{color:#999;font-size:13px} .price b{color:#DC2626;font-size:18px}
.btn{background:#16a34a;color:white;padding:8px 16px;border-radius:20px;text-decoration:none;font-size:13px;display:inline-block;font-weight:bold}
.stock{font-size:11px;color:#16a34a;font-weight:bold;margin-bottom:6px}
.why{background:white;margin:15px;padding:20px;border-radius:14px;text-align:center}
.why h3{margin-bottom:10px} .why p{font-size:13px;line-height:22px}
.contact{background:#16a34a;color:white;text-align:center;padding:30px 10px}
.contact h2{margin-bottom:8px} .contact a{color:white;font-weight:bold;font-size:18px;text-decoration:none}
.footer{background:black;color:white;text-align:center;padding:12px;font-size:12px}
#lightbox{position:fixed;inset:0;background:rgba(0,0,0,.92);display:none;align-items:center;justify-content:center;z-index:1000;padding:10px}
#lightbox img{max-width:95%;max-height:90%;border-radius:15px}
</style></head><body>
<div id="lightbox" onclick="this.style.display='none'"><img id="lbImg"></div>
<div class="header"><h1>LEE <span>SPICE</span></h1><p>Fresh Spices • Seasoning • Best Taste in Harare</p></div>
<div class="nav"><a href="#">Home</a><a href="#spices">Spices</a><a href="#seasoning">Seasoning</a><a href="https://wa.me/263782619094">WhatsApp</a></div>
<div class="hero"><h2>Make Your Food Taste <span>AMAZING!</span></h2><p>Fresh, Strong, Original Spices. Delivery Available in Harare!</p><a class="btn-green" href="https://wa.me/263782619094?text=Hi LEE SPICE! I want to order">📲 Order Now - 078 261 9094</a><br><br><a class="btn-red" href="#spices">Shop Spices ↓</a></div>
<h2 class="cat-title" id="spices">🌶️ Spices</h2><div class="grid">
{% for p in spices %}<div class="card">{% if p.is_photo %}<img src="{{p.img_src}}" onclick="openZoom('{{p.img_src}}')">{% else %}<div class="img">{{p.img_src}}</div>{% endif %}<span class="badge">{{p.cat}}</span><h3>{{p.name}}</h3><p>{{p.desc}}</p><div class="stock">● {{p.stock}}</div><div class="price"><b>${{p.price}}</b> <s>${{p.old}}</s></div><a class="btn" href="https://wa.me/263782619094?text={{p.wa_text}}">Order on WhatsApp</a></div>{% endfor %}</div>
<h2 class="cat-title" id="seasoning">🧂 Seasoning</h2><div class="grid">
{% for p in seasoning %}<div class="card">{% if p.is_photo %}<img src="{{p.img_src}}" onclick="openZoom('{{p.img_src}}')">{% else %}<div class="img">{{p.img_src}}</div>{% endif %}<span class="badge">{{p.cat}}</span><h3>{{p.name}}</h3><p>{{p.desc}}</p><div class="stock">● {{p.stock}}</div><div class="price"><b>${{p.price}}</b> <s>${{p.old}}</s></div><a class="btn" href="https://wa.me/263782619094?text={{p.wa_text}}">Order on WhatsApp</a></div>{% endfor %}</div>
<div class="why"><h3>Why Buy From LEE SPICE?</h3><p>✅ Fresh & Strong - Not Old Stock<br>✅ Cash on Delivery in Harare<br>✅ Bulk Discount Available<br>✅ Best Prices in Town</p></div>
<div class="contact"><h2>Contact Us</h2><p>Call / WhatsApp</p><a href="tel:+263782619094">078 261 9094</a><br><br><a style="background:white;color:#16a34a;padding:10px 20px;border-radius:25px;text-decoration:none;font-weight:bold" href="https://wa.me/263782619094">Chat on WhatsApp</a></div>
<div class="footer">© 2026 LEE SPICE • Harare, Zimbabwe • <a href="/admin" style="color:white;">Admin Login</a></div>
<script>function openZoom(src){document.getElementById('lbImg').src=src;document.getElementById('lightbox').style.display='flex';}</script>
</body></html>
"""
LOGIN_HTML = """<!DOCTYPE html><html><head><title>Admin</title><meta name="viewport" content="width=device-width, initial-scale=1"><style>*{box-sizing:border-box}body{font-family:Arial;background:#7C2D12;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0;padding:10px}.box{background:white;width:100%;max-width:340px;border-radius:20px;overflow:hidden}.top{background:#7C2D12;color:white;padding:18px;text-align:center}.top h1{margin:0}.top h1 span{color:#FACC15}.body{padding:14px}input{width:100%;padding:11px;margin:5px 0;border-radius:12px;border:2px solid #7C2D12}button{background:#16a34a;color:white;border:none;padding:12px;width:100%;border-radius:12px;font-weight:900}.error{background:#DC2626;color:white;padding:8px;border-radius:10px;text-align:center;font-size:12px}</style></head><body><div class="box"><div class="top"><h1>LEE <span>SPICE</span></h1><p>Admin Login</p></div><div class="body">{% if error %}<div class="error">{{error}}</div>{% endif %}<form method="POST"><input type="password" name="password" placeholder="Password - lee123" required><button>LOGIN</button></form></div></div></body></html>"""
ADMIN_HTML = """
<!DOCTYPE html><html><head><title>LEE SPICE Admin</title><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
*{box-sizing:border-box;max-width:100%}body{font-family:Arial;margin:0;background:#FFF8F0}.wrap{max-width:420px;margin:0 auto;padding:8px}
.top{background:#7C2D12;color:white;padding:14px;border-radius:15px;text-align:center}.top h1{margin:0}.top h1 span{color:#FACC15}
.card{background:white;padding:12px;margin:8px 0;border-radius:15px;box-shadow:0 4px 12px rgba(0,0,0,.07)}
input,select,textarea{width:100%;padding:9px;margin:4px 0;border-radius:10px;border:1px solid #DDD;font-size:12px}
button{padding:10px;width:100%;border-radius:10px;border:none;color:white;font-weight:800;font-size:12px}
.b1{background:#7C2D12}.b2{background:#DC2626}.b3{background:#16a34a}.b4{background:#F59E0B}
.upload-box{border:2px dashed #2563eb;border-radius:12px;padding:10px;text-align:center;background:#EFF6FF;margin:5px 0}
#preview{width:100%;height:220px;object-fit:cover;border-radius:10px;display:none;margin-top:6px}
.prod{display:flex;gap:7px;align-items:center;padding:6px 0;border-bottom:1px solid #EEE}
.prod img{width:120px;height:120px;object-fit:cover;border-radius:12px;flex-shrink:0;cursor:pointer;border:2px solid #2563eb}
.prod .emoji{width:120px;height:120px;display:flex;align-items:center;justify-content:center;font-size:50px;background:#FFF8F0;border-radius:12px;flex-shrink:0}
.prod-info{flex:1;min-width:0}.prod-info b{font-size:12px;display:block}.prod-info span{font-size:11px;color:#666}
.del{background:#DC2626;color:white;border:none;padding:6px 9px;border-radius:8px;font-size:11px;width:auto}
.msg{background:#16a34a;color:white;padding:7px;border-radius:10px;font-size:12px;text-align:center}.err{background:#DC2626;color:white;padding:7px;border-radius:10px;font-size:12px;text-align:center}
#lightbox{position:fixed;inset:0;background:rgba(0,0,0,.92);display:none;align-items:center;justify-content:center;z-index:1000;padding:10px}
#lightbox img{max-width:95%;max-height:90%;border-radius:15px}
</style></head><body><div class="wrap">
<div id="lightbox" onclick="this.style.display='none'"><img id="lbImg"></div>
<div class="top"><h1>LEE <span>SPICE</span> Admin</h1><p>078 261 9094 • Harare</p></div>
{% if msg %}<p class="msg">✅ {{msg}}</p>{% endif %}{% if err %}<p class="err">❌ {{err}}</p>{% endif %}
<div class="card"><h3>➕ Add Spice - Camera or Gallery</h3>
<form action="/admin/add" method="POST" enctype="multipart/form-data" onsubmit="return checkPhoto()">
<label>🟢 NAME</label><input name="name" placeholder="e.g. Curry Powder" required>
<label>📂 CATEGORY</label><select name="cat"><option>Spices</option><option>Seasoning</option></select>
<label>🔴 PRICE - Type 2 or $2 both OK</label><input name="price" placeholder="2" required>
<label>⚪ OLD PRICE</label><input name="old" placeholder="3" required>
<label>📝 DESCRIPTION</label><textarea name="desc" placeholder="500g - ..." rows="2"></textarea>
<label>🔵 PHOTO</label>
<div class="upload-box">
<button type="button" class="b1" onclick="document.getElementById('cameraInput').click()" style="margin-bottom:6px;">📸 TAKE PHOTO</button>
<button type="button" class="b4" onclick="document.getElementById('galleryInput').click()">🖼️ CHOOSE FROM GALLERY</button>
<input type="file" id="cameraInput" name="photo_camera" accept="image/*" capture="environment" style="display:none" onchange="previewPhoto(this)">
<input type="file" id="galleryInput" name="photo" accept="image/*" style="display:none" onchange="previewPhoto(this)">
<img id="preview"><div id="uploadStatus" style="font-size:12px;font-weight:800;margin-top:6px"></div>
</div>
<label>🟠 STOCK</label><select name="stock"><option>In Stock</option><option>Out of Stock</option></select>
<button class="b1" id="addBtn">✅ Add Spice With Photo - UPLOAD NOW</button></form></div>
<div class="card"><h3>📦 Products ({{products|length}})</h3>
{% for p in products %}<div class="prod">{% if p.is_photo %}<img src="{{p.img_src}}" onclick="openZoom('{{p.img_src}}')">{% else %}<div class="emoji">{{p.img_src}}</div>{% endif %}<div class="prod-info"><b>{{p.name}}</b><span>{{p.cat}} • ${{p.price}} • {{p.stock}}</span></div><a href="/admin/delete/{{p.id}}" onclick="return confirm('Move to Trash?')"><button class="del">Delete</button></a></div>{% endfor %}</div>
<div class="card"><h3>🗑️ Trash ({{trash|length}})</h3>
{% for p in trash %}<div class="prod">{% if p.is_photo %}<img src="{{p.img_src}}" onclick="openZoom('{{p.img_src}}')">{% else %}<div class="emoji">{{p.img_src}}</div>{% endif %}<div class="prod-info"><b>{{p.name}}</b><span>${{p.price}} • Deleted</span></div><a href="/admin/restore/{{p.id}}"><button class="del" style="background:#16a34a;">Restore</button></a><a href="/admin/delete_forever/{{p.id}}" onclick="return confirm('Delete FOREVER?')"><button class="del">Forever</button></a></div>{% endfor %}{% if not trash %}<p style="font-size:12px;color:#666;">Trash empty.</p>{% endif %}</div>
<div class="card"><h3>🔑 Change Password</h3><form action="/admin/change_password" method="POST"><input type="password" name="old" placeholder="Old Password" required><input type="password" name="new" placeholder="New Password" required><input type="password" name="confirm" placeholder="Confirm New Password" required><button class="b2">Change Password</button></form></div>
<div class="card"><a href="/"><button class="b4">👀 VIEW AS CUSTOMER</button></a><div style="height:7px;"></div><a href="/admin/logout"><button class="b2">Logout</button></a></div>
</div>
<script>
function openZoom(src){document.getElementById('lbImg').src=src;document.getElementById('lightbox').style.display='flex';}
function previewPhoto(input){ if(input.files && input.files[0]){ var r=new FileReader(); r.onload=function(e){ var img=document.getElementById('preview'); img.src=e.target.result; img.style.display='block'; document.getElementById('uploadStatus').innerHTML='✅ Photo selected - Now press Add Spice 👇'; document.getElementById('uploadStatus').style.color='#16a34a'; }; r.readAsDataURL(input.files[0]); } }
function checkPhoto(){ if(document.getElementById('cameraInput').files.length===0 && document.getElementById('galleryInput').files.length===0){ alert('Please pick a photo first'); return false; } document.getElementById('addBtn').innerText='⏳ UPLOADING...'; return true; }
</script>
</body></html>
"""
@app.route('/')
def home():
    ps = load_products()
    for p in ps:
        p["img_src"] = img_src(p); p["is_photo"] = is_photo(p)
        p["wa_text"] = urllib.parse.quote(f"Hi LEE SPICE! I want to order {p['name']} - ${p['price']}")
    spices = [p for p in ps if p['cat']=="Spices"]
    seasoning = [p for p in ps if p['cat']=="Seasoning"]
    return render_template_string(HOME_HTML, spices=spices, seasoning=seasoning)
@app.route('/admin', methods=['GET','POST'])
def admin():
    if request.method=='POST':
        if request.form.get('password')==get_password():
            session['admin']=True; return redirect(url_for('admin'))
        else: return render_template_string(LOGIN_HTML, error="Wrong password!")
    if not session.get('admin'): return render_template_string(LOGIN_HTML, error=None)
    ps = load_products()
    for p in ps: p["img_src"]=img_src(p); p["is_photo"]=is_photo(p)
    tr = load_trash()
    for p in tr: p["img_src"]=img_src(p); p["is_photo"]=is_photo(p)
    return render_template_string(ADMIN_HTML, products=ps, trash=tr, msg=request.args.get('msg'), err=request.args.get('err'))
@app.route('/admin/logout')
def admin_logout(): session.pop('admin',None); return redirect('/admin')
@app.route('/admin/change_password', methods=['POST'])
def change_password():
    if not session.get('admin'): return redirect('/admin')
    old=request.form.get('old',''); new=request.form.get('new',''); confirm=request.form.get('confirm','')
    if old!=get_password(): return redirect(url_for('admin', err="Old password wrong!"))
    if new!=confirm: return redirect(url_for('admin', err="Passwords do not match!"))
    set_password(new); return redirect(url_for('admin', msg="Password changed!"))
@app.route('/admin/add', methods=['POST'])
def admin_add():
    if not session.get('admin'): return redirect('/admin')
    ps=load_products(); nid=max([p['id'] for p in ps],default=0)+1
    trash_ids=[p['id'] for p in load_trash()]
    while nid in trash_ids: nid+=1
    img_name="🌶️"; f=None
    if 'photo_camera' in request.files and request.files['photo_camera'].filename != "":
        f=request.files['photo_camera']
    elif 'photo' in request.files and request.files['photo'].filename != "":
        f=request.files['photo']
    if f:
        data = f.read()
        ext = f.filename.rsplit('.',1)[-1].lower() if '.' in f.filename else "jpg"
        if ext not in ALLOWED: ext="jpg"
        mime = "image/jpeg" if ext in ("jpg","jpeg") else f"image/{ext}"
        img_name = f"data:{mime};base64," + base64.b64encode(data).decode()
        try: open(os.path.join(UPLOAD_FOLDER, f"product_{nid}.{ext}"), "wb").write(data)
        except: pass
    else:
        return redirect(url_for('admin', err="No photo selected! Tap CAMERA or GALLERY first."))
    ps.append({"id":nid,"name":request.form.get('name'),"cat":request.form.get('cat'),"price":clean_price(request.form.get('price')),"old":clean_price(request.form.get('old')),"img":img_name,"desc":request.form.get('desc'),"stock":request.form.get('stock')})
    save_products(ps); return redirect(url_for('admin', msg="Photo UPLOADED! Spice added!"))
@app.route('/admin/delete/<int:pid>')
def admin_delete(pid):
    if not session.get('admin'): return redirect('/admin')
    ps=load_products(); trash=load_trash()
    for p in ps:
        if p['id']==pid: trash.append(p)
    save_trash(trash); save_products([p for p in ps if p['id']!=pid])
    return redirect(url_for('admin', msg="Moved to Trash!"))
@app.route('/admin/restore/<int:pid>')
def admin_restore(pid):
    if not session.get('admin'): return redirect('/admin')
    trash=load_trash(); ps=load_products()
    for p in trash:
        if p['id']==pid: ps.append(p)
    save_products(ps); save_trash([p for p in trash if p['id']!=pid])
    return redirect(url_for('admin', msg="Product Restored!"))
@app.route('/admin/delete_forever/<int:pid>')
def admin_delete_forever(pid):
    if not session.get('admin'): return redirect('/admin')
    save_trash([p for p in load_trash() if p['id']!=pid])
    return redirect(url_for('admin', msg="Deleted Forever!"))
if __name__=='__main__':
    port=int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)