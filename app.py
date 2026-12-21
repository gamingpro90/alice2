# AK TECH - FINAL - Gallery Upload + Online Ready - V2
from flask import Flask, render_template_string, request, redirect, session, url_for, jsonify
import urllib.parse, json, os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "aktech-secret-123"
PHONE = "263776009413"
CALL_PHONE = "0776009413"
FACEBOOK_URL = "https://www.facebook.com/AliceKariyo"
EMAIL = "kariyoalice850@gmail.com"
DATA_FILE = "products.json"
TRASH_FILE = "trash.json"
PASS_FILE = "admin.json"
UPLOAD_FOLDER = "static"
ALLOWED = {"png","jpg","jpeg","webp","gif"}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

if not os.path.exists(PASS_FILE):
    json.dump({"password": "aktech123"}, open(PASS_FILE, "w"))
def get_password():
    return json.load(open(PASS_FILE)).get("password", "aktech123")
def set_password(n):
    json.dump({"password": n}, open(PASS_FILE, "w"))

if not os.path.exists(DATA_FILE):
    default = [
        {"id": 1, "name": "Blue / Navy", "price": 10, "img": "pic3.jpg", "stock": "In Stock"},
        {"id": 2, "name": "Green / Navy", "price": 10, "img": "pic1.jpg", "stock": "In Stock"},
        {"id": 3, "name": "Red / Navy", "price": 10, "img": "pic1.jpg", "stock": "In Stock"},
        {"id": 4, "name": "Orange / Navy", "price": 10, "img": "pic2.jpg", "stock": "In Stock"},
    ]
    json.dump(default, open(DATA_FILE, "w"))
if not os.path.exists(TRASH_FILE):
    json.dump([], open(TRASH_FILE, "w"))
def load_products():
    return json.load(open(DATA_FILE))
def save_products(d):
    json.dump(d, open(DATA_FILE, "w"))
def load_trash():
    try: return json.load(open(TRASH_FILE))
    except: return []
def save_trash(d):
    json.dump(d, open(TRASH_FILE, "w"))

def price_for_size(size_str):
    try:
        if ":" in str(size_str):
            return float(str(size_str).split(":")[1])
    except:
        pass
    return 10
def clean_size(size_str):
    if ":" in str(size_str):
        return str(size_str).split(":")[0]
    return str(size_str)

HOME_HTML = """
<!DOCTYPE html><html><head><title>AKZ TECH - Worksuit $10-$15</title>
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
<style>
*{box-sizing:border-box;max-width:100%}
body{font-family:Arial;margin:0;background:#F8F9FB;color:#111;overflow-x:hidden}
.wrap{max-width:480px;margin:0 auto}
.topbar{background:#0A2342;color:white;padding:9px 10px;display:flex;justify-content:space-between;align-items:center;position:sticky;top:0;z-index:20}
.topbar h1{margin:0;font-size:20px}.topbar h1 span{color:#FF7A00}
.cart-btn{background:#FF7A00;color:white;border:none;padding:6px 10px;border-radius:20px;font-weight:bold;font-size:11px}
.hero{background:#0A2342;color:white;padding:12px 10px;text-align:center}
.hero h2{margin:0;font-size:18px}.hero h2 span{color:#FF7A00}
.hero p{margin:3px 0;font-size:11px;color:#D6E0EE}
.price-big{background:#FF7A00;color:white;display:inline-block;padding:4px 12px;border-radius:20px;font-size:16px;font-weight:900;margin-top:5px}
.promo{background:#D32F2F;color:white;display:inline-block;padding:3px 8px;border-radius:20px;font-size:10px;font-weight:bold;margin-top:5px}
.cart-box{background:white;margin:7px;padding:9px;border-radius:10px;text-align:left}
.cart-box h3{margin:0;font-size:12px}
input,textarea{width:100%;padding:8px;border-radius:7px;border:1px solid #DDD;margin:4px 0;font-size:12px}
.order-btn{background:#25D366;color:white;border:none;padding:9px;width:100%;border-radius:7px;font-weight:900;font-size:12px}
.section{padding:7px}.section h3{font-size:12px;margin:3px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(100px,1fr));gap:7px}
.card{background:#fff;border:1px solid #EEE;border-radius:10px;overflow:hidden}
.card img{width:100%;height:160px;object-fit:cover;display:block;cursor:pointer}
.card-body{padding:6px;text-align:left}
.card-body h4{margin:0;font-size:11px;min-height:22px}
.stars{color:#FF7A00;font-size:9px}.stock{color:#0A7A42;font-size:9px;font-weight:bold}
.price{font-size:14px;font-weight:900;margin:2px 0}.price s{font-size:9px;color:#999}.price span{font-size:8px;color:#D32F2F;background:#FFE8E8;padding:1px 4px;border-radius:6px}
select{width:100%;padding:5px;border-radius:6px;border:1px solid #DDD;background:#F8F8F8;margin:3px 0;font-size:11px}
.add-btn{background:#0A2342;color:white;border:none;padding:7px;width:100%;border-radius:6px;font-weight:800;font-size:11px}
.add-btn:active{transform:scale(.96);background:#FF7A00}.add-btn.added{background:#0A7A42 !important}
.bulk{background:#FFF7ED;border:1px solid #FFD9A8;margin:7px;padding:9px;border-radius:10px;text-align:center}.bulk h3{color:#D32F2F;margin:0;font-size:12px}
.contact-box{background:white;margin:7px;padding:10px;border-radius:10px;text-align:center}
.contact-box h3{margin:0 0 6px;font-size:13px}
.cbtn{display:block;text-decoration:none;color:white;padding:10px;border-radius:8px;font-weight:800;font-size:12px;margin:5px 0}
.fb{background:#1877F2}.call{background:#0A2342}.mail{background:#FF7A00}.wa{background:#25D366}
.footer{background:#0A2342;color:white;padding:12px 10px;text-align:center;font-size:11px}.footer b{color:#FF7A00}.footer a{color:white}
#toast{position:fixed;bottom:16px;left:50%;transform:translateX(-50%);background:#111;color:white;padding:9px 14px;border-radius:20px;font-weight:bold;font-size:11px;display:none;z-index:999;white-space:nowrap}
#lightbox{position:fixed;inset:0;background:rgba(0,0,0,.9);display:none;align-items:center;justify-content:center;z-index:1000;padding:10px}
#lightbox img{max-width:95%;max-height:90%;border-radius:10px}
</style></head><body><div class="wrap">
<div id="toast">Added</div>
<div id="lightbox" onclick="this.style.display='none'"><img id="lbImg"></div>
<div class="topbar"><h1>AK <span>TECH</span></h1><button class="cart-btn" onclick="document.getElementById('cartBox').scrollIntoView({behavior:'smooth'})">🛒 (<span id="cartCount">{{cart|length}}</span>) $<span id="cartTotal">{{total}}</span></button></div>
<div class="hero"><h2>Worksuit <span>$10 - $15</span></h2><p>Small Sizes $10 • Big Sizes 44+ $15 • Durable • Reflective</p><div class="price-big">$10 SMALL / $15 BIG</div><br><span class="promo">🔥 Ends 30 Dec 2026</span></div>
<div class="cart-box" id="cartBox"><h3>🛒 Cart - $<span id="cartTotal2">{{total}}</span></h3>
<div id="cartItems">{% for item in cart %}<p style="font-size:11px;margin:2px 0;">{{item.name}} | {{item.size}} | Qty {{item.qty}} | ${{item.price*item.qty}} <a href="/remove/{{loop.index0}}">❌</a></p>{% endfor %}{% if not cart %}<p style="font-size:11px;color:#666;">Cart empty. Add below.</p>{% endif %}</div>
{% if cart %}<form action="/checkout" method="POST"><input name="name" placeholder="Your Name" required><button class="order-btn">Order on WhatsApp</button></form>{% endif %}</div>
<div class="section"><h3>All Colours 👇 Tap photo to zoom</h3><div class="grid">
{% for p in products %}
<div class="card"><img src="/static/{{p.img}}" onclick="openZoom('/static/{{p.img}}')"><div class="card-body">
<h4>{{p.name}}</h4><div class="stars">★★★★★</div><div class="stock">● {{p.stock}}</div>
<div class="price">${{p.price}} <s>$15</s> <span>-33%</span></div>
<select id="size-{{p.id}}" onchange="updatePrice({{p.id}}, this)"><option value="S:10">S - $10</option><option value="M:10">M - $10</option><option value="L:10">L - $10</option><option value="38:10">38 - $10</option><option value="40:10">40 - $10</option><option value="42:10">42 - $10</option><option value="44:15">44 - $15</option><option value="46:15">46 - $15</option><option value="48:15">48 - $15</option><option value="50:15">50 - $15</option><option value="XL:15">XL - $15</option><option value="XXL:15">XXL - $15</option></select>
<button class="add-btn" onclick="addToCart({{p.id}}, this)">+ Add</button>
</div></div>
{% endfor %}</div></div>
<div class="bulk"><h3>Bulk Orders Welcome</h3><p style="font-size:11px;margin:3px 0;">10+ suits = discount</p><a href="https://wa.me/263776009413?text=Hello%20AK%20TECH%2C%20I%20want%20BULK%20ORDER"><button style="background:#FF7A00;color:white;border:none;padding:8px;width:100%;border-radius:7px;font-weight:800;font-size:11px;">Ask for Bulk Discount</button></a></div>

<div class="contact-box"><h3>📞 Contact / Queries / Quotation</h3>
<a class="cbtn call" href="tel:0776009413">📞 TAP TO CALL - 0776009413</a>
<a class="cbtn wa" href="https://wa.me/263776009413?text=Hello%20AKZ%20TECH%2C%20I%20have%20a%20query">💬 WhatsApp Query</a>
<a class="cbtn fb" href="https://www.facebook.com/AliceKariyo" target="_blank">📘 Facebook Page - Alice Kariyo</a>
<a class="cbtn mail" href="mailto:kariyoalice850@gmail.com?subject=Quotation%20Request%20-%20AK%20TECH&body=Hello%20AK%20TECH%2C%0A%0AI%20want%20a%20quotation%20for%3A%0A">📧 Email for Quotation</a>
<form action="/query" method="POST"><input name="qname" placeholder="Your Name" required><textarea name="qmsg" placeholder="Your Query / Quotation Request..." rows="3" required></textarea><button class="order-btn" style="background:#0A2342;">Send Query on WhatsApp</button></form>
</div>

<div class="footer"><p>📞 <b>0776009413 / 0784426930</b> | 📧 kariyoalice850@gmail.com</p><p>📍 Warren Park 1 Shops, Harare</p><p><a href="/admin">Admin Login</a></p></div>
</div>
<script>
function openZoom(src){document.getElementById('lbImg').src=src;document.getElementById('lightbox').style.display='flex';}
function updatePrice(pid, sel){ var parts=sel.value.split(':'); var price=parts[1]; var card=sel.closest('.card-body'); var pd=card.querySelector('.price'); if(price=='15'){ pd.innerHTML='$15 <s>$20</s> <span>-25%</span>'; } else { pd.innerHTML='$10 <s>$15</s> <span>-33%</span>'; } }
function showToast(m){var t=document.getElementById('toast');t.innerText=m;t.style.display='block';setTimeout(()=>t.style.display='none',1400);}
async function addToCart(pid, btn){
  var sizeVal=document.getElementById('size-'+pid).value; var parts=sizeVal.split(':'); var size=parts[0]; var price=parts[1]; var old=btn.innerText; btn.innerText='Adding...'; btn.disabled=true;
  try{
    let res=await fetch('/api/add',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:pid,size:size,price:price})});
    let d=await res.json();
    document.getElementById('cartCount').innerText=d.count;
    document.getElementById('cartTotal').innerText=d.total;
    document.getElementById('cartTotal2').innerText=d.total;
    let html=''; if(d.cart.length===0) html='<p>Cart empty.</p>'; else d.cart.forEach((it,idx)=>{ html+=`<p style="font-size:11px;">${it.name} | ${it.size} | Qty ${it.qty} | $${it.price*it.qty} <a href="/remove/${idx}">❌</a></p>`; });
    document.getElementById('cartItems').innerHTML=html;
    btn.innerText='✅ Added!'; btn.classList.add('added'); showToast('✅ Added '+d.last_added+' '+size+' $'+price);
    setTimeout(()=>{btn.innerText=old;btn.classList.remove('added');btn.disabled=false;location.reload();},800);
  }catch(e){ window.location.href='/add/'+pid+'?size='+encodeURIComponent(sizeVal); }
}
</script>
</body></html>
"""

LOGIN_HTML = """<!DOCTYPE html><html><head><title>Admin</title><meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1"><style>*{box-sizing:border-box}body{font-family:Arial;background:#F0F3F8;display:flex;justify-content:center;align-items:center;min-height:100vh;margin:0;padding:10px}.box{background:white;width:100%;max-width:320px;border-radius:14px;overflow:hidden}.top{background:#0A2342;color:white;padding:14px;text-align:center}.top h1{margin:0;font-size:22px}.top h1 span{color:#FF7A00}.body{padding:12px}input{width:100%;padding:9px;margin:5px 0;border-radius:8px;border:1px solid #0A2342}button{background:#0A7A42;color:white;border:none;padding:10px;width:100%;border-radius:8px;font-weight:900}.error{background:#D32F2F;color:white;padding:7px;border-radius:7px;text-align:center;font-size:12px}#popup{position:fixed;top:15px;left:50%;transform:translateX(-50%);padding:10px 16px;border-radius:20px;color:white;font-weight:bold;font-size:13px;z-index:999;display:none}</style></head><body>
<div id="popup"></div>
<div class="box"><div class="top"><h1>AK <span>TECH</span></h1><p>Admin Login</p></div><div class="body">{% if error %}<div class="error">{{error}}</div>{% endif %}<form method="POST"><input type="password" name="password" placeholder="Password" required><button>LOGIN</button></form></div></div>
<script>
function showPopup(msg,ok){var p=document.getElementById('popup');p.innerText=msg;p.style.background=ok?'#0A7A42':'#D32F2F';p.style.display='block';setTimeout(()=>p.style.display='none',2500);}
{% if error %}showPopup('❌ Incorrect Password!', false);{% endif %}
{% if success %}showPopup('✅ Login Successful!', true);{% endif %}
</script></body></html>"""

ADMIN_HTML = """
<!DOCTYPE html><html><head><title>AK TECH Admin</title><meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1">
<style>
*{box-sizing:border-box;max-width:100%}
body{font-family:Arial;margin:0;background:#EEF2F7;overflow-x:hidden}
.wrap{max-width:420px;margin:0 auto;padding:8px}
.top{background:#0A2342;color:white;padding:10px;border-radius:10px;text-align:center}
.top h1{margin:0;font-size:19px}.top h1 span{color:#FF7A00}.top p{margin:2px 0 0;font-size:11px;color:#BFD0E6}
.card{background:white;padding:10px;margin:8px 0;border-radius:10px}
.card h3{font-size:13px;margin:0 0 7px}
input,select{width:100%;padding:8px;margin:4px 0;border-radius:7px;border:1px solid #DDD;font-size:12px;background:#F9F9F9}
button{padding:9px;width:100%;border-radius:7px;border:none;color:white;font-weight:800;font-size:12px}
.b1{background:#0A2342}.b2{background:#D32F2F}.b3{background:#0A7A42}.b4{background:#FF7A00}.b5{background:#1877F2}
.upload-box{border:2px dashed #0A2342;border-radius:10px;padding:10px;text-align:center;background:#F0F6FF;margin:5px 0}
#preview{width:100%;height:220px;object-fit:cover;border-radius:8px;display:none;margin-top:6px}
.prod{display:flex;gap:7px;align-items:center;padding:6px 0;border-bottom:1px solid #EEE}
.prod img{width:60px;height:60px;object-fit:cover;border-radius:6px;flex-shrink:0}
.prod-info{flex:1;min-width:0}.prod-info b{font-size:12px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.prod-info span{font-size:11px;color:#666}
.del{background:#D32F2F;color:white;border:none;padding:6px 9px;border-radius:6px;font-size:11px;width:auto;flex-shrink:0}
.msg{background:#0A7A42;color:white;padding:7px;border-radius:7px;font-size:12px;text-align:center}.err{background:#D32F2F;color:white;padding:7px;border-radius:7px;font-size:12px;text-align:center}
#popup{position:fixed;top:15px;left:50%;transform:translateX(-50%);padding:10px 16px;border-radius:20px;color:white;font-weight:bold;font-size:13px;z-index:999;display:none;white-space:nowrap}
</style></head><body><div class="wrap">
<div id="popup"></div>
<div class="top"><h1>AKZ <span>TECH</span> Admin</h1><p>Warren Park 1 Shops • 0776009413 / 0784426930</p></div>
{% if msg %}<p class="msg">✅ {{msg}}</p>{% endif %}{% if err %}<p class="err">❌ {{err}}</p>{% endif %}

<div class="card"><h3>➕ Add Product - Camera or Gallery - Bigger Photo</h3>
<form action="/admin/add" method="POST" enctype="multipart/form-data">
<input name="name" placeholder="Name e.g. Yellow Worksuit" required>
<input name="price" placeholder="Price e.g. 10" required>
<div class="upload-box">
<b style="font-size:12px;color:#0A2342;">📸 Choose Photo - Camera OR Gallery</b><br><br>
<button type="button" class="b1" onclick="document.getElementById('cameraInput').click()" style="margin-bottom:6px;">📸 TAKE PHOTO WITH CAMERA</button>
<button type="button" class="b5" onclick="document.getElementById('galleryInput').click()">🖼️ CHOOSE FROM GALLERY</button>
<input type="file" id="cameraInput" name="photo_camera" accept="image/*" capture="environment" style="display:none" onchange="previewPhoto(this); copyFile(this,'galleryInput')">
<input type="file" id="galleryInput" name="photo" accept="image/*" style="display:none" onchange="previewPhoto(this)">
<img id="preview">
<p style="font-size:10px;color:#666;margin:3px 0;">Camera button opens camera. Gallery button opens your photos. Photo will show BIG.</p>
</div>
<select name="stock"><option>In Stock</option><option>Out of Stock</option></select>
<button class="b1">✅ Add Product With Photo</button></form></div>

<div class="card"><h3>📦 Products ({{products|length}})</h3>
{% for p in products %}<div class="prod"><img src="/static/{{p.img}}"><div class="prod-info"><b>{{p.name}}</b><span>${{p.price}} • {{p.stock}}</span></div><a href="/admin/delete/{{p.id}}" onclick="return confirm('Move to Trash? You can restore it later.')"><button class="del">Delete</button></a></div>{% endfor %}
{% if not products %}<p style="font-size:12px;color:#666;">No products yet.</p>{% endif %}</div>

<div class="card"><h3>🗑️ Trash / Deleted ({{trash|length}}) - Restore Here</h3>
{% for p in trash %}<div class="prod"><img src="/static/{{p.img}}"><div class="prod-info"><b>{{p.name}}</b><span>${{p.price}} • Deleted</span></div><a href="/admin/restore/{{p.id}}"><button class="del" style="background:#0A7A42;">Restore</button></a> <a href="/admin/delete_forever/{{p.id}}" onclick="return confirm('Delete FOREVER? Cannot undo!')"><button class="del">Forever</button></a></div>{% endfor %}
{% if not trash %}<p style="font-size:12px;color:#666;">Trash empty.</p>{% endif %}</div>

<div class="card"><h3>🔑 Change Password</h3>
<form action="/admin/change_password" method="POST"><input type="password" name="old" placeholder="Old Password" required><input type="password" name="new" placeholder="New Password" required><input type="password" name="confirm" placeholder="Confirm New Password" required><button class="b2">Change Password</button></form></div>
<div class="card"><a href="/"><button class="b4">View Website</button></a><div style="height:7px;"></div><a href="/admin/logout"><button class="b2">Logout</button></a></div>
</div>
<script>
function showPopup(msg,ok){var p=document.getElementById('popup');p.innerText=msg;p.style.background=ok?'#0A7A42':'#D32F2F';p.style.display='block';setTimeout(()=>p.style.display='none',2500);}
{% if login_success %}showPopup('✅ Login Successful!', true);{% endif %}
{% if msg %}showPopup('✅ {{msg}}', true);{% endif %}
function copyFile(src, destId){ /* camera file is submitted as photo_camera, handled in backend */ }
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
@app.route('/query', methods=['POST'])
def query():
    qname=request.form.get('qname','Customer'); qmsg=request.form.get('qmsg','')
    text=f"Hello AKZ TECH, Query from {qname}:\n{qmsg}"
    return redirect(f"https://wa.me/{PHONE}?text={urllib.parse.quote(text)}")
@app.route('/api/add', methods=['POST'])
def api_add():
    d=request.get_json(force=True); pid=int(d.get('id')); size_raw=d.get('size','L')
    size=clean_size(size_raw)
    try: price=float(d.get('price') or price_for_size(size_raw) or 10)
    except: price=10
    p=next((x for x in load_products() if x['id']==pid),None); cart=session.get('cart',[])
    if p:
        f=False
        for it in cart:
            if it['id']==pid and it['size']==size and it['price']==price: it['qty']+=1; f=True
        if not f: cart.append({"id":p['id'],"name":p['name'],"price":price,"size":size,"qty":1})
        session['cart']=cart
    total=sum(i['price']*i['qty'] for i in cart)
    return jsonify({"cart":cart,"count":len(cart),"total":total,"last_added":p['name'] if p else ""})
@app.route('/add/<int:pid>')
def add_to_cart(pid):
    p=next((x for x in load_products() if x['id']==pid),None); size_raw=request.args.get('size','L'); size=clean_size(size_raw); price=price_for_size(size_raw); cart=session.get('cart',[])
    for it in cart:
        if it['id']==pid and it['size']==size and it['price']==price: it['qty']+=1; session['cart']=cart; return redirect(url_for('home'))
    if p: cart.append({"id":p['id'],"name":p['name'],"price":price,"size":size,"qty":1})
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
    name=request.form.get('name','Customer'); cart=session.get('cart',[])
    if not cart: return redirect(url_for('home'))
    lines=["Hello AK TECH, New Order:"]
    for it in cart: lines.append(f"- {it['name']} | Size: {it['size']} | Qty: {it['qty']} | ${it['price']*it['qty']}")
    total=sum(i['price']*i['qty'] for i in cart); lines.append(f"TOTAL: ${total}"); lines.append(f"Name: {name}"); lines.append("Promotion runs until 30 Dec 2026")
    session['cart']=[]
    return redirect(f"https://wa.me/{PHONE}?text={urllib.parse.quote(chr(10).join(lines))}")
@app.route('/admin', methods=['GET','POST'])
def admin():
    login_success = request.args.get('login') == 'success'
    if request.method=='POST':
        if request.form.get('password')==get_password():
            session['admin']=True
            return redirect(url_for('admin', login='success'))
        else:
            return render_template_string(LOGIN_HTML, error="Wrong password!", success=False)
    if not session.get('admin'): return render_template_string(LOGIN_HTML, error=None, success=False)
    return render_template_string(ADMIN_HTML, products=load_products(), trash=load_trash(), msg=request.args.get('msg'), err=request.args.get('err'), login_success=login_success)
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
    # also consider trash ids to avoid clash
    trash_ids=[p['id'] for p in load_trash()]
    while nid in trash_ids: nid+=1
    img_name = "pic1.jpg"
    # 1. Camera file (photo_camera) OR Gallery file (photo) - whichever was used
    f = None
    if 'photo_camera' in request.files and request.files['photo_camera'].filename != "":
        f = request.files['photo_camera']
    elif 'photo' in request.files and request.files['photo'].filename != "":
        f = request.files['photo']
    if f:
        ext = f.filename.rsplit('.',1)[-1].lower() if '.' in f.filename else "jpg"
        if ext not in ALLOWED: ext="jpg"
        img_name = f"product_{nid}.{ext}"
        f.save(os.path.join(UPLOAD_FOLDER, img_name))
    elif request.form.get('img'):
        img_name = request.form.get('img')
    ps.append({"id":nid,"name":request.form.get('name'),"price":float(request.form.get('price')),"img":img_name,"stock":request.form.get('stock')})
    save_products(ps); return redirect(url_for('admin', msg="Product added with photo!"))
@app.route('/admin/delete/<int:pid>')
def admin_delete(pid):
    if not session.get('admin'): return redirect('/admin')
    ps=load_products(); trash=load_trash()
    for p in ps:
        if p['id']==pid: trash.append(p)
    save_trash(trash)
    save_products([p for p in ps if p['id']!=pid])
    return redirect(url_for('admin', msg="Moved to Trash! You can Restore it below."))
@app.route('/admin/restore/<int:pid>')
def admin_restore(pid):
    if not session.get('admin'): return redirect('/admin')
    trash=load_trash(); ps=load_products()
    for p in trash:
        if p['id']==pid: ps.append(p)
    save_products(ps)
    save_trash([p for p in trash if p['id']!=pid])
    return redirect(url_for('admin', msg="Product Restored!"))
@app.route('/admin/delete_forever/<int:pid>')
def admin_delete_forever(pid):
    if not session.get('admin'): return redirect('/admin')
    save_trash([p for p in load_trash() if p['id']!=pid])
    return redirect(url_for('admin', msg="Deleted Forever!"))

if __name__=='__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)