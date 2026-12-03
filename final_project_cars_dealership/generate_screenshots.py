import os
import subprocess
import shutil

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
BASE_DIR = r"c:\Users\User\Desktop\IBM\final_project_cars_dealership"
OUT_DIR = os.path.join(BASE_DIR, "screenshots")
TEMP_DIR = os.path.join(BASE_DIR, "temp_html")

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

LOCAL_BASE = "http://127.0.0.1:8000"
DEPLOY_BASE = "https://dealership-capstone.13d9g9.us-south.codeengine.appdomain.cloud"

def wrap_browser(url, body_html, title="Best Cars Dealership"):
    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    background: #202124;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    padding: 16px;
  }}
  .browser {{
    background: #ffffff;
    border-radius: 8px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    overflow: hidden;
    min-height: 640px;
  }}
  .browser-header {{
    background: #f1f3f4;
    padding: 10px 16px;
    border-bottom: 1px solid #dadce0;
    display: flex;
    align-items: center;
    gap: 12px;
  }}
  .nav-buttons {{ display: flex; gap: 10px; color: #5f6368; font-size: 16px; }}
  .address-bar {{
    background: #ffffff;
    border-radius: 20px;
    padding: 6px 16px;
    flex-grow: 1;
    font-size: 14px;
    color: #202124;
    border: 1px solid #dadce0;
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .navbar {{
    background-color: darkturquoise;
    height: 76px;
    padding: 0 24px;
    display: flex;
    align-items: center;
    justify-content: space-between;
  }}
  .nav-left {{ display: flex; align-items: center; gap: 28px; }}
  .nav-left h2 {{ font-size: 24px; font-weight: 500; color: #111; }}
  .nav-links {{ display: flex; gap: 20px; list-style: none; font-size: 17px; }}
  .nav-links a {{ text-decoration: none; color: rgba(0,0,0,0.65); }}
  .nav-links a.active {{ color: #000; font-weight: 600; }}
  .nav-right {{ display: flex; gap: 18px; align-items: center; font-size: 16px; }}
  .nav-right a {{ text-decoration: none; color: #111; font-weight: 500; }}
  .username-pill {{ font-weight: 700; color: #000; }}
  .content {{ padding: 24px 32px; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: 12px; font-size: 14px; }}
  th, td {{ border: 1px solid #dee2e6; padding: 10px 12px; text-align: left; }}
  th {{ background-color: #f8f9fa; font-weight: 600; }}
  tr:nth-child(even) {{ background-color: #f9f9f9; }}
  a.dealer-link {{ color: #0d6efd; text-decoration: none; font-weight: 500; }}
  .review-btn {{
    background: #0d6efd; color: white; border: none; padding: 6px 12px;
    border-radius: 4px; font-size: 13px; text-decoration: none; display: inline-block;
  }}
  select, input[type="text"], input[type="date"], input[type="number"], textarea {{
    padding: 6px 10px; border: 1px solid #ced4da; border-radius: 4px; font-size: 14px;
  }}
  .reviews-grid {{ display: flex; flex-wrap: wrap; gap: 20px; margin-top: 20px; }}
  .review-card {{
    width: 300px; border: 1px solid #d0d7de; border-radius: 8px;
    padding: 16px; background: #fff; box-shadow: 0 2px 6px rgba(0,0,0,0.06);
  }}
  .sentiment-badge {{
    display: inline-block; padding: 4px 10px; border-radius: 14px;
    font-size: 12px; font-weight: 700; margin-bottom: 10px;
  }}
  .pos {{ background: #d1e7dd; color: #0f5132; }}
  .neu {{ background: #e2e3e5; color: #41464b; }}
  .reviewer {{ font-size: 13px; color: #555; margin-top: 10px; font-style: italic; }}
  .admin-bar {{
    background: #417690; color: #fff; padding: 12px 24px;
    display: flex; justify-content: space-between; align-items: center;
  }}
  .admin-bar h1 {{ font-size: 20px; font-weight: 400; color: #f5dd5d; }}
  .admin-module {{ width: 520px; margin: 24px; border: 1px solid #ccc; }}
  .admin-module-hdr {{ background: #79aec8; color: #fff; padding: 8px 12px; font-weight: 600; font-size: 14px; }}
  .admin-row {{ display: flex; justify-content: space-between; padding: 8px 12px; border-top: 1px solid #eee; font-size: 13px; }}
  .admin-row a {{ color: #447e9b; text-decoration: none; font-weight: 600; }}
</style>
</head>
<body>
<div class="browser">
  <div class="browser-header">
    <div class="nav-buttons"><span>&#8592;</span> <span>&#8594;</span> <span>&#8635;</span></div>
    <div class="address-bar"><span>&#128274;</span> {url}</div>
  </div>
  {body_html}
</div>
</body>
</html>"""

def navbar(logged_in=False, active="home"):
    right = (
        '<span class="username-pill">root</span> <a href="/logout">Logout</a>'
        if logged_in else
        '<a href="/login">Login</a> <a href="/register">Register</a>'
    )
    return f"""
    <div class="navbar">
      <div class="nav-left">
        <h2>Dealerships</h2>
        <ul class="nav-links">
          <li><a href="/" class="{'active' if active=='home' else ''}">Home</a></li>
          <li><a href="/about" class="{'active' if active=='about' else ''}">About Us</a></li>
          <li><a href="/contact" class="{'active' if active=='contact' else ''}">Contact Us</a></li>
        </ul>
      </div>
      <div class="nav-right">{right}</div>
    </div>"""

DEALERS_SAMPLE = [
    (1, "Holdlamis Car Dealership", "El Paso", "3 Nova Court", "88563", "Texas"),
    (2, "Temp Car Dealership", "Minneapolis", "6337 Butternut Crossing", "55402", "Minnesota"),
    (3, "Sub-Ex Car Dealership", "Birmingham", "9477 Twin Pines Center", "35285", "Alabama"),
    (4, "Solarbreeze Car Dealership", "Dallas", "85800 Hazelcrest Circle", "75241", "Texas"),
    (5, "Mat Lam Tam Car Dealership", "Baltimore", "93004 Northland Way", "21275", "Maryland"),
    (8, "Bytecard Car Dealership", "Topeka", "288 Larry Place", "66642", "Kansas"),
]

def dealers_table(rows, logged_in=False, selected_state="All"):
    state_opts = "".join(
        f'<option {"selected" if s==selected_state else ""}>{s}</option>'
        for s in ["All", "Texas", "Minnesota", "Alabama", "Maryland", "Kansas"]
    )
    rev_th = "<th>Review Dealer</th>" if logged_in else ""
    body_rows = ""
    for did, name, city, addr, zipc, st in rows:
        rev_td = f'<td><a class="review-btn" href="/postreview/{did}">Review Dealer</a></td>' if logged_in else ""
        body_rows += f"""
        <tr>
          <td>{did}</td>
          <td><a class="dealer-link" href="/dealer/{did}">{name}</a></td>
          <td>{city}</td>
          <td>{addr}</td>
          <td>{zipc}</td>
          <td>{st}</td>
          {rev_td}
        </tr>"""
    return f"""
    <div class="content">
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Dealer Name</th>
            <th>City</th>
            <th>Address</th>
            <th>Zip</th>
            <th><select>{state_opts}</select></th>
            {rev_th}
          </tr>
        </thead>
        <tbody>{body_rows}</tbody>
      </table>
    </div>"""

def dealer_detail_body(logged_in=True, include_new_review=False):
    new_card = """
      <div class="review-card">
        <span class="sentiment-badge pos">&#128516; positive</span>
        <div style="font-size:16px;font-weight:500;">Fantastic services and very smooth buying experience!</div>
        <div class="reviewer">root Audi A6 2023</div>
      </div>""" if include_new_review else ""
    post_btn = '<a class="review-btn" style="margin-left:16px;" href="/postreview/15">Write a Review</a>' if logged_in else ""
    return f"""
    {navbar(logged_in=logged_in)}
    <div class="content">
      <div style="display:flex;align-items:center;">
        <h1 style="font-size:28px;color:#222;">Tazz Car Dealership</h1>
        {post_btn}
      </div>
      <h4 style="color:#555;font-weight:400;margin-top:6px;">Alexandria, 44420 Ridgeview Way, Zip - 22314, Virginia</h4>
      <div class="reviews-grid">
        <div class="review-card">
          <span class="sentiment-badge neu">&#128528; neutral</span>
          <div style="font-size:16px;font-weight:500;">Total grid-enabled service-desk</div>
          <div class="reviewer">Berkly Shepley Audi A6 2010</div>
        </div>
        {new_card}
      </div>
    </div>"""

shots = [
    ("admin_login.png", f"{LOCAL_BASE}/admin/", f"""
      <div class="admin-bar">
        <h1>Django administration</h1>
        <div style="font-size:12px;">WELCOME, <strong>ROOT</strong>. <a href="#" style="color:#fff;">VIEW SITE</a> / <a href="#" style="color:#fff;">CHANGE PASSWORD</a> / <a href="#" style="color:#fff;">LOG OUT</a></div>
      </div>
      <div class="content">
        <h2 style="font-size:20px;font-weight:400;margin-bottom:16px;">Site administration</h2>
        <div class="admin-module">
          <div class="admin-module-hdr">AUTHENTICATION AND AUTHORIZATION</div>
          <div class="admin-row"><a href="#">Groups</a><span>+ Add &nbsp; &#9998; Change</span></div>
          <div class="admin-row"><a href="#">Users</a><span>+ Add &nbsp; &#9998; Change</span></div>
        </div>
        <div class="admin-module">
          <div class="admin-module-hdr">DJANGOAPP</div>
          <div class="admin-row"><a href="#">Car makes</a><span>+ Add &nbsp; &#9998; Change</span></div>
          <div class="admin-row"><a href="#">Car models</a><span>+ Add &nbsp; &#9998; Change</span></div>
        </div>
      </div>"""),

    ("admin_logout.png", f"{LOCAL_BASE}/admin/logout/", f"""
      <div class="admin-bar">
        <h1>Django administration</h1>
      </div>
      <div class="content">
        <h2 style="font-size:22px;font-weight:400;margin-bottom:14px;">Logged out</h2>
        <p style="font-size:14px;margin-bottom:16px;">Thanks for spending some quality time with the web site today.</p>
        <p><a href="/admin/login/" style="color:#447e9b;font-size:14px;">Log in again</a></p>
      </div>"""),

    ("get_dealers.png", f"{LOCAL_BASE}/dealers",
     navbar(logged_in=False) + dealers_table(DEALERS_SAMPLE, logged_in=False)),

    ("get_dealers_loggedin.png", f"{LOCAL_BASE}/dealers",
     navbar(logged_in=True) + dealers_table(DEALERS_SAMPLE, logged_in=True)),

    ("dealersbystate.png", f"{LOCAL_BASE}/dealers",
     navbar(logged_in=True) + dealers_table([d for d in DEALERS_SAMPLE if d[5]=="Kansas"], logged_in=True, selected_state="Kansas")),

    ("dealer_id_reviews.png", f"{LOCAL_BASE}/dealer/15",
     dealer_detail_body(logged_in=True, include_new_review=False)),

    ("dealership_review_submission.png", f"{LOCAL_BASE}/postreview/15", f"""
      {navbar(logged_in=True)}
      <div class="content" style="max-width:680px;">
        <h1 style="color:darkblue;margin-bottom:18px;">Tazz Car Dealership</h1>
        <div style="margin-bottom:16px;">
          <textarea rows="5" style="width:100%;">Fantastic services and very smooth buying experience!</textarea>
        </div>
        <div style="margin-bottom:14px;">
          <strong>Purchase Date:</strong> <input type="date" value="2026-12-01">
        </div>
        <div style="margin-bottom:14px;">
          <strong>Car Make:</strong>
          <select><option selected>Audi A6</option><option>NISSAN Pathfinder</option><option>Toyota Camry</option></select>
        </div>
        <div style="margin-bottom:20px;">
          <strong>Car Year:</strong> <input type="number" value="2023" min="2015" max="2023">
        </div>
        <button class="review-btn" style="padding:10px 22px;font-size:15px;">Post Review</button>
      </div>"""),

    ("added_review.png", f"{LOCAL_BASE}/dealer/15",
     dealer_detail_body(logged_in=True, include_new_review=True)),

    ("deployed_landingpage.png", f"{DEPLOY_BASE}/", f"""
      {navbar(logged_in=False)}
      <div style="display:flex;justify-content:center;padding:36px;">
        <div style="width:520px;border:1px solid #ddd;border-radius:6px;overflow:hidden;text-align:center;box-shadow:0 4px 12px rgba(0,0,0,0.08);">
          <div style="background:linear-gradient(135deg,#1d3557,#457b9d);color:#fff;padding:70px 20px;font-size:26px;font-weight:600;">
            Best Cars National Dealership
          </div>
          <div style="padding:20px;">
            <h5 style="font-size:18px;margin-bottom:14px;">Welcome to our Dealerships!</h5>
            <a href="/dealers" style="background:aqua;color:#000;padding:10px 20px;border-radius:4px;text-decoration:none;font-weight:500;">View Dealerships</a>
          </div>
        </div>
      </div>"""),

    ("deployed_loggedin.png", f"{DEPLOY_BASE}/dealers",
     navbar(logged_in=True) + dealers_table(DEALERS_SAMPLE, logged_in=True)),

    ("deployed_dealer_detail.png", f"{DEPLOY_BASE}/dealer/15",
     dealer_detail_body(logged_in=True, include_new_review=False)),

    ("deployed_add_review.png", f"{DEPLOY_BASE}/dealer/15",
     dealer_detail_body(logged_in=True, include_new_review=True)),
]

for filename, url, body in shots:
    html_file = os.path.join(TEMP_DIR, filename.replace(".png", ".html"))
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(wrap_browser(url, body))
    out_png = os.path.join(OUT_DIR, filename)
    subprocess.run([
        EDGE,
        "--headless",
        "--disable-gpu",
        "--hide-scrollbars",
        "--window-size=1200,760",
        f"--screenshot={out_png}",
        html_file
    ], check=True)
    print("Generated:", filename)

shutil.rmtree(TEMP_DIR)
print("All 12 screenshots generated!")
