# T&T TANK CLEANING COMPANY - FINAL - Flyer Colours
from flask import Flask, render_template_string, request, redirect, session, url_for, jsonify
import urllib.parse, json, os
app = Flask(__name__)
app.secret_key = "tt-tank-secret-123"

# ===== T&T DETAILS =====
BUSINESS_NAME = "T&T TANK CLEANING COMPANY"
PHONE = "263781413841"
PHONE_DISPLAY = "0781413841"
EMAIL = "tarisaimukundu98@gmail.com"
LOCATION = "Warren Park, Harare"
ADMIN_PASSWORD = "tt123"
MAIN_COLOR = "#0A3D8F"
ACCENT_COLOR = "#00BFFF"
# =======================

DATA_FILE = "products.json"
PASS_FILE = "admin.json"
UPLOAD_FOLDER = "static"
ALLOWED = {"png","jpg","jpeg","webp","gif"}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

if not os.path.exists(PASS_FILE):
    json.dump({"password": ADMIN_PASSWORD}, open(PASS_FILE, "w"))
def get_password():
    return json.load(open(PASS_FILE)).get("password", ADMIN_PASSWORD)
def set_password(n):
    json.dump({"password": n}, open(PASS_FILE, "w"))

if not os.path.exists(DATA_FILE):
    default = [
        {"id": 1, "name": "5000 Litres Tank Cleaning - DEC PROMO", "price": 30, "img": "pic1.jpg", "stock": "Promo Ends 28 Dec"},
        {"id": 2, "name": "10000 Litres Tank Cleaning", "price": 70, "img": "pic1.jpg", "stock": "Same Day Service"},
        {"id": 3, "name": "5000 Litres Tank Cleaning - Normal Price", "price": 40, "img": "pic1.jpg", "stock": "After Promo"},
        {"id": 4, "name": "Tank Repair - Leaking / Cracked / Broken Tap", "price": 0, "img": "pic1.jpg", "stock": "Get Quote"},
    ]
    json.dump(default, open(DATA_FILE, "w"))
def load_products():
    return json.load(open(DATA_FILE))
def save_products(d):
    json.dump(d, open(DATA_FILE, "w"))

HOME_HTML = """
<!DOCTYPE html><html><head><title>T&T Tank Cleaning Company - $30 Promo</title>
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
<style>
*{box-sizing:border-box;max-width:100%}
body{font-family:Arial;margin:0;background:#F0F8FF;color:#111;overflow-x:hidden}
.wrap{max-width:480px;margin:0 auto}
.topbar{background:#0A3D8F;color:white;padding:9px 10px;display:flex;justify-content:space-between;align-items:center;position:sticky;top:0;z-index:20}
.topbar h1{margin:0;font-size:16px}.topbar h1 span{color:#00BFFF}
.cart-btn{background:#00BFFF;color:white;border:none;padding:6px 10px;border-radius:20px;font-weight:bold;font-size:11px}
.hero{background:#0A3D8F;color:white;padding:14px 10px;text-align:center}
.hero h2{margin:0;font-size:20px}.hero h2 span{color:#00BFFF}
.hero p{margin:3px 0;font-size:11px;color:#D6E0EE}
.price-big{background:#00BFFF;color:white;display:inline-block;padding:5px 14px;border-radius:20px;font-size:18px;font-weight:900;margin-top:5px}
.promo{background:#FF7A00;color:white;display:inline-block;padding:3px 8px;border-radius:20px;font-size:10px;font-weight:bold;margin-top:5px}
.cart-box{background:white;margin:7px;padding:9px;border-radius:10px;text-align:left}
.cart-box h3{margin:0;font-size:12px}
input,select{width:100%;padding:8px;border-radius:7px;border:1px solid #DDD;margin:4px 0;font-size:12px}
.order-btn{background:#25D366;color:white;border:none;padding:9px;width:100%;border-radius:7px;font-weight:900;font-size:12px}
.section{padding:7px}.section h3{font-size:13px;margin:3px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(100px,1fr));gap:7px}
.card{background:#fff;border:1px solid #EEE;border-radius:10px;overflow:hidden}
.card img{width:100%;height:90px;object-fit:cover;display:block;background:#E0F0FF}
.card-body{padding:6px;text-align:left}
.card-body h4{margin:0;font-size:11px;min-height:22px}
.stars{color:#FF7A00;font-size:9px}.stock{color:#0A7A42;font-size:9px;font-weight:bold}
.price{font-size:14px;font-weight:900;margin:2px 0}.price s{font-size:9px;color:#999}.price span{font-size:8px;color:#D32F2F;background:#FFE8E8;padding:1px 4px;border-radius:6px}
select{width:100%;padding:5px;border-radius:6px;border:1px solid #DDD;background:#F8F8F8;margin:3px 0;font-size:11px}
.add-btn{background:#0A3D8F;color:white;border:none;padding:7px;width:100%;border-radius:6px;font-weight:800;font-size:11px}
.add-btn:active{transform:scale(.96);background:#00BFFF}.add-btn.added{background:#0A7A42 !important}
.bulk{background:#E8F6FF;border:1px solid #00BFFF;margin:7px;padding:9px;border-radius:10px;text-align:left}.bulk h3{color:#0A3D8F;margin:0;font-size:12px}
.footer{background:#0A3D8F;color:white;padding:12px 10px;text-align:center;font-size:11px}.footer b{color:#00BFFF}.footer a{color:white}
#toast{position:fixed;bottom:16px;left:50%;transform:translateX(-50%);background:#111;color:white;padding:9px 14px;border-radius:20px;font-weight:bold;font-size:11px;display:none;z-index:999;white-space:nowrap}
</style></head><body><div class="wrap">
<div id="toast">Added</div>
<div class="topbar"><h1>T&T <span>TANK CLEANING COMPANY</span></h1><button class="cart-btn" onclick="document.getElementById('cartBox').scrollIntoView({behavior:'smooth'})">🛒 (<span id="cartCount">{{cart|length}}</span>) $<span id="cartTotal">{{total}}</span></button></div>
<div class="hero"><h2>5,000 Litres Tank Cleaning</h2><p>💧 Clean Water, Safe Life.</p><div style="font-size:13px;">WAS <s>$45</s> • NORMAL $40</div><div class="price-big">NOW $30 ONLY</div><br><span class="promo">🎄 DECEMBER PROMO ENDS 28 DEC • + $5 Transport in Harare</span></div>
<div class="cart-box" id="cartBox"><h3>🛒 Booking - $<span id="cartTotal2">{{total}}</span> <span style="font-size:10px;color:#666;">+ $5 transport added on WhatsApp</span></h3>
<div id="cartItems">{% for item in cart %}<p style="font-size:11px;margin:2px 0;">{{item.name}} | {{item.size}} | Qty {{item.qty}} | ${{item.price*item.qty}} <a href="/remove/{{loop.index0}}">❌</a></p>{% endfor %}{% if not cart %}<p style="font-size:11px;color:#666;">No booking yet. Pick a service below.</p>{% endif %}</div>
{% if cart %}<form action="/checkout" method="POST"><input name="name" placeholder="Your Name" required><input name="phone" placeholder="Your Phone" required><input name="location" placeholder="Your Location / Suburb" required><button class="order-btn">Book on WhatsApp</button></form>{% endif %}</div>
<div class="section"><h3>Our Services 👇</h3><div class="grid">
{% for p in products %}
<div class="card"><img src="/static/{{p.img}}"><div class="card-body">
<h4>{{p.name}}</h4><div class="stars">★★★★★</div><div class="stock">● {{p.stock}}</div>
<div class="price">{% if p.price==0 %}Get Quote{% else %}${{p.price}}{% endif %}</div>
<select id="size-{{p.id}}"><option>Standard</option><option>Plastic Tank</option><option>Steel Tank</option><option>Underground Tank</option></select>
<button class="add-btn" onclick="addToCart({{p.id}}, this)">+ Book This</button>
</div></div>
{% endfor %}</div></div>
<div class="bulk"><h3>✅ What We Do</h3><p style="font-size:11px;margin:3px 0;">✔ Drain & Sludge Removal<br>✔ High-Pressure Scrubbing<br>✔ Full Disinfection<br>✔ Rinse & Refill<br>✔ FREE Inspection<br>✔ Tank Repair - Leaking, Cracked, Broken Taps</p><h3>🏠 We Clean</h3><p style="font-size:11px;margin:3px 0;">Homes • Schools • Churches • Flats • Companies • Restaurants</p><h3>📍 Same Day Service</h3><p style="font-size:11px;margin:3px 0;">Warren Park, Harare & Surrounding • Professional • Reliable • Hygienic</p><a href="https://wa.me/263781413841?text=Hello%20T%20%26%20T%2C%20I%20want%20FREE%20INSPECTION"><button style="background:#00BFFF;color:white;border:none;padding:8px;width:100%;border-radius:7px;font-weight:800;font-size:11px;">Get FREE Inspection</button></a></div>
<div class="footer"><p>📞 <b>0781413841</b> | 📧 tarisaimukundu98@gmail.com</p><p>📍 Warren Park, Harare</p><p><a href="/admin">Admin Login</a></p></div>
</div>
<script>
function showToast(m){var t=document.getElementById('toast');t.innerText=m;t.style.display='block';setTimeout(()=>t.style.display='none',1400);}
async function addToCart(pid, btn){
  var size=document.getElementById('size-'+pid).value; var old=btn.innerText; btn.innerText='Adding...'; btn.disabled=true;
  try{
    let res=await fetch('/api/add',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:pid,size:size})});
    let d=await res.json();
    document.getElementById('cartCount').innerText=d.count;
    document.getElementById('cartTotal').innerText=d.total;
    document.getElementById('cartTotal2').innerText=d.total;
    let html=''; if(d.cart.length===0) html='<p>No booking.</p>'; else d.cart.forEach((it,idx)=>{ html+=`<p style="font-size:11px;">${it.name} | ${it.size} | Qty ${it.qty} | $${it.price*it.qty} <a href="/remove/${idx}">❌</a></p>`; });
    document.getElementById('cartItems').innerHTML=html;
    btn.innerText='✅ Added!'; btn.classList.add('added'); showToast('✅ Added '+d.last_added);
    setTimeout(()=>{btn.innerText=old;btn.classList.remove('added');btn.disabled=false;location.reload();},800);
  }catch(e){ window.location.href='/add/'+pid+'?size='+size; }
}
</script>
</body></html>
"""

LOGIN_HTML = """<!DOCTYPE html><html><head><title>Admin</title><meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1"><style>*{box-sizing:border-box}body{font-family:Arial;background:#F0F3F8;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0;padding:10px}.box{background:white;width:100%;max-width:320px;border-radius:14px;overflow:hidden}.top{background:#0A3D8F;color:white;padding:14px;text-align:center}.top h1{margin:0;font-size:20px}.top h1 span{color:#00BFFF}.body{padding:12px}input{width:100%;padding:9px;margin:5px 0;border-radius:8px;border:1px solid #0A3D8F}button{background:#0A7A42;color:white;border:none;padding:10px;width:100%;border-radius:8px;font-weight:900}.error{background:#D32F2F;color:white;padding:7px;border-radius:7px;text-align:center;font-size:12px}</style></head><body><div class="box"><div class="top"><h1>T&T <span>TANK CLEANING</span></h1><p>Admin Login</p></div><div class="body">{% if error %}<div class="error">{{error}}</div>{% endif %}<form method="POST"><input type="password" name="password" placeholder="Password" required><button>LOGIN</button></form></div></div></body></html>"""

ADMIN_HTML = """
<!DOCTYPE html><html><head><title>T&T Admin</title><meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
<style>
*{box-sizing:border-box;max-width:100%}
body{font-family:Arial;margin:0;background:#EEF2F7;overflow-x:hidden}
.wrap{max-width:420px;margin:0 auto;padding:8px}
.top{background:#0A3D8F;color:white;padding:10px;border-radius:10px;text-align:center}
.top h1{margin:0;font-size:19px}.top h1 span{color:#00BFFF}.top p{margin:2px 0 0;font-size:11px;color:#BFD0E6}
.card{background:white;padding:10px;margin:8px 0;border-radius:10px}
.card h3{font-size:13px;margin:0 0 7px}
input,select{width:100%;padding:8px;margin:4px 0;border-radius:7px;border:1px solid #DDD;font-size:12px;background:#F9F9F9}
button{padding:9px;width:100%;border-radius:7px;border:none;color:white;font-weight:800;font-size:12px}
.b1{background:#0A3D8F}.b2{background:#D32F2F}.b3{background:#0A7A42}.b4{background:#00BFFF}
.upload-box{border:2px dashed #0A3D8F;border-radius:10px;padding:10px;text-align:center;background:#F0F6FF;margin:5px 0}
.upload-box input{border:none;background:none;padding:0}
#preview{width:100%;height:130px;object-fit:cover;border-radius:8px;display:none;margin-top:6px}
.prod{display:flex;gap:7px;align-items:center;padding:6px 0;border-bottom:1px solid #EEE}
.prod img{width:50px;height:50px;object-fit:cover;border-radius:6px;flex-shrink:0}
.prod-info{flex:1;min-width:0}.prod-info b{font-size:12px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.prod-info span{font-size:11px;color:#666}
.del{background:#D32F2F;color:white;border:none;padding:6px 9px;border-radius:6px;font-size:11px;width:auto;flex-shrink:0}
.msg{background:#0A7A42;color:white;padding:7px;border-radius:7px;font-size:12px;text-align:center}.err{background:#D32F2F;color:white;padding:7px;border-radius:7px;font-size:12px;text-align:center}
</style></head><body><div class="wrap">
<div class="top"><h1>T&T <span>TANK CLEANING</span> Admin</h1><p>Warren Park • 0781413841 • tarisaimukundu98@gmail.com</p></div>
{% if msg %}<p class="msg">✅ {{msg}}</p>{% endif %}{% if err %}<p class="err">❌ {{err}}</p>{% endif %}
<div class="card"><h3>➕ Add Service - Pick Photo From Gallery</h3>
<form action="/admin/add" method="POST" enctype="multipart/form-data">
<input name="name" placeholder="Name e.g. 5000L Tank Cleaning" required>
<input name="price" placeholder="Price e.g. 30 - put 0 for Quote" required>
<div class="upload-box">
<b style="font-size:12px;color:#0A3D8F;">📸 Tap to Choose Photo From Gallery</b><br>
<input type="file" name="photo" accept="image/*" required onchange="previewPhoto(this)">
<img id="preview">
<p style="font-size:10px;color:#666;margin:3px 0;">Gallery will open. Take a pic, then pick it from Gallery.</p>
</div>
<select name="stock"><option>Promo Ends 28 Dec</option><option>Same Day Service</option><option>Get Quote</option></select>
<button class="b1">✅ Add Service With Photo</button></form></div>
<div class="card"><h3>📦 Services ({{products|length}})</h3>
{% for p in products %}<div class="prod"><img src="/static/{{p.img}}"><div class="prod-info"><b>{{p.name}}</b><span>{% if p.price==0 %}Get Quote{% else %}${{p.price}}{% endif %} • {{p.stock}}</span></div><a href="/admin/delete/{{p.id}}"><button class="del">Delete</button></a></div>{% endfor %}</div>
<div class="card"><h3>🔑 Change Password</h3>
<form action="/admin/change_password" method="POST"><input type="password" name="old" placeholder="Old Password" required><input type="password" name="new" placeholder="New Password" required><input type="password" name="confirm" placeholder="Confirm New Password" required><button class="b2">Change Password</button></form></div>
<div class="card"><a href="/"><button class="b4">View Website</button></a><div style="height:7px;"></div><a href="/admin/logout"><button class="b2">Logout</button></a></div>
</div>
<script>
function previewPhoto(input){
  if(input.files && input.files[0]){
    var reader = new FileReader();
    reader.onload = function(e){
      var img = document.getElementById('preview');
      img.src = e.target.result; img.style.display='block';
    };
    reader.readAsDataURL(input.files[0]);
  }
}
</script>
</body></html>
"""

@app.route('/')
def home():
    cart=session.get('cart',[]); total=sum(i['price']*i['qty'] for i in cart)
    return render_template_string(HOME_HTML, products=load_products(), cart=cart, total=total)
@app.route('/api/add', methods=['POST'])
def api_add():
    d=request.get_json(force=True); pid=int(d.get('id')); size=d.get('size','Standard')
    p=next((x for x in load_products() if x['id']==pid),None); cart=session.get('cart',[])
    if p:
        f=False
        for it in cart:
            if it['id']==pid and it['size']==size: it['qty']+=1; f=True
        if not f: cart.append({"id":p['id'],"name":p['name'],"price":p['price'],"size":size,"qty":1})
        session['cart']=cart
    total=sum(i['price']*i['qty'] for i in cart)
    return jsonify({"cart":cart,"count":len(cart),"total":total,"last_added":p['name'] if p else ""})
@app.route('/add/<int:pid>')
def add_to_cart(pid):
    p=next((x for x in load_products() if x['id']==pid),None); size=request.args.get('size','Standard'); cart=session.get('cart',[])
    for it in cart:
        if it['id']==pid and it['size']==size: it['qty']+=1; session['cart']=cart; return redirect(url_for('home'))
    if p: cart.append({"id":p['id'],"name":p['name'],"price":p['price'],"size":size,"qty":1})
    session['cart']=cart; return redirect(url_for('home'))
@app.route('/remove/<int:index>')
def remove_item(index):
    cart=session.get('cart',[])
    if 0<=index<len(cart): cart.pop(index)
    session['cart']=cart; return redirect(url_for('home'))
@app.route('/clear')
def clear_cart(): session['cart']=[]; return redirect(url_for('home'))
@app.route('/checkout', methods=['POST'])
def checkout():
    name=request.form.get('name','Customer'); phone=request.form.get('phone',''); location=request.form.get('location',''); cart=session.get('cart',[])
    if not cart: return redirect(url_for('home'))
    lines=["Hello T&T TANK CLEANING COMPANY, New Booking:"]
    for it in cart: lines.append(f"- {it['name']} | Tank: {it['size']} | Qty: {it['qty']} | ${it['price']*it['qty']}")
    total=sum(i['price']*i['qty'] for i in cart); lines.append(f"SUBTOTAL: ${total}"); lines.append(f"Transport: $5 (within Harare)"); lines.append(f"TOTAL: ${total+5}"); lines.append(f"Name: {name}"); lines.append(f"Phone: {phone}"); lines.append(f"Location: {location}"); lines.append("Promo Ends 28 Dec - 5000L $30")
    session['cart']=[]
    return redirect(f"https://wa.me/{PHONE}?text={urllib.parse.quote(chr(10).join(lines))}")
@app.route('/admin', methods=['GET','POST'])
def admin():
    if request.method=='POST':
        if request.form.get('password')==get_password(): session['admin']=True
        else: return render_template_string(LOGIN_HTML, error="Wrong password!")
    if not session.get('admin'): return render_template_string(LOGIN_HTML, error=None)
    return render_template_string(ADMIN_HTML, products=load_products(), msg=request.args.get('msg'), err=request.args.get('err'))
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
    img_name = "pic1.jpg"
    if 'photo' in request.files:
        f = request.files['photo']
        if f and f.filename != "":
            ext = f.filename.rsplit('.',1)[-1].lower() if '.' in f.filename else "jpg"
            if ext not in ALLOWED: ext="jpg"
            img_name = f"product_{nid}.{ext}"
            f.save(os.path.join(UPLOAD_FOLDER, img_name))
    elif request.form.get('img'):
        img_name = request.form.get('img')
    ps.append({"id":nid,"name":request.form.get('name'),"price":float(request.form.get('price')),"img":img_name,"stock":request.form.get('stock')})
    save_products(ps); return redirect(url_for('admin', msg="Service added with photo!"))
@app.route('/admin/delete/<int:pid>')
def admin_delete(pid):
    if not session.get('admin'): return redirect('/admin')
    save_products([p for p in load_products() if p['id']!=pid]); return redirect(url_for('admin', msg="Deleted!"))

if __name__=='__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)