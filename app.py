import time
import requests
from flask import Flask, redirect, render_template_string

app = Flask(__name__)

BOT_TOKEN = "8610141860:AAHCySY_1nlk7nHNUvBhKqrTbufskdIVyHg"
CHANNEL_ID = -1002819154198
EXPIRE_MINUTES = 1
FALLBACK_LINK = "https://t.me/+7e5Q8udhisQ2OGM9"

HTML_PAGE = """
<!DOCTYPE html>
<html lang="hi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Join Official Telegram Channel</title>
 <!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s)
{if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};
if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];
s.parentNode.insertBefore(t,s)}(window, document,'script',
'https://connect.facebook.net/en_US/fbevents.js');
fbq('init', '1540922317855242');
fbq('track', 'PageView');
</script>
<noscript><img height="1" width="1" style="display:none"
src="https://www.facebook.com/tr?id=1540922317855242&ev=PageView&noscript=1"
/></noscript>
<!-- End Meta Pixel Code --> 
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: system-ui, -apple-system, sans-serif; }
    body {
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      background: linear-gradient(135deg, #0b132b, #1c2541);
      color: #ffffff;
      padding: 20px;
    }
    .card {
      width: 100%;
      max-width: 420px;
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid rgba(255, 255, 255, 0.14);
      border-radius: 20px;
      padding: 32px 24px;
      text-align: center;
      box-shadow: 0 20px 40px rgba(0,0,0,0.35);
    }
    .badge {
      display: inline-block;
      background: rgba(36, 161, 222, 0.18);
      color: #5bc0eb;
      font-size: 13px;
      font-weight: 600;
      padding: 6px 14px;
      border-radius: 999px;
      margin-bottom: 16px;
    }
    h1 { font-size: 24px; margin-bottom: 10px; line-height: 1.3; }
    p { font-size: 15px; color: #cbd5e1; margin-bottom: 24px; line-height: 1.5; }
    .btn {
      display: block;
      width: 100%;
      background: #24A1DE;
      color: #fff;
      text-decoration: none;
      font-size: 17px;
      font-weight: 700;
      padding: 16px;
      border-radius: 12px;
    }
    .note { margin-top: 14px; font-size: 12px; color: #94a3b8; }
  </style>
</head>
<body>
  <div class="card">
    <div class="badge">Official Telegram Channel</div>
    <img src="https://i.ibb.co/JR7nC1wn/IMG-20261128-WA0067.jpg" alt="Profile Photo" style="width: 96px; height: 96px; border-radius: 50%; object-fit: cover; margin: 0 auto 16px; display: block; border: 2px solid #24A1DE;" />

    <h1>दैनिक अपडेट्स और मार्केट एनालिसिस</h1>
    <p>नीचे दिए गए बटन पर क्लिक करें। आपका पर्सनल जॉइन लिंक तुरंत तैयार होकर खुल जाएगा।</p>
    <a href="/join" class="btn">Subscribe to Channel</a>
    <div class="note">सुरक्षा के लिए प्रत्येक लिंक 1 मिनट के लिए मान्य है</div>
  </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

@app.route("/join")
def generate_and_redirect():
    expire_time = int(time.time()) + (EXPIRE_MINUTES * 60)
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/createChatInviteLink"
    payload = {
        "chat_id": CHANNEL_ID,
        "name": f"web_{int(time.time()) % 100000}",
        "expire_date": expire_time,
        "creates_join_request": True
    }
    try:
        res = requests.post(url, json=payload, timeout=8).json()
        if res.get("ok"):
            invite_link = res["result"]["invite_link"]
            return redirect(invite_link, code=302)
    except Exception:
        pass
    return redirect(FALLBACK_LINK, code=302)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
