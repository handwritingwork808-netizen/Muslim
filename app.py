import re
import time
import requests
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

BOT_TOKEN = "8610141860:AAHCySY_1nlk7nHNUvBhKqrTbufskdIVyHg"
CHANNEL_ID = -1002819154198
EXPIRE_MINUTES = 1
FALLBACK_LINK = "https://t.me/+7e5Q8udhisQ2OGM9"


def to_tg_deep_link(invite_link: str) -> str:
    """
    https://t.me/+ABC123 या https://t.me/joinchat/ABC123 को
    tg://join?invite=ABC123 में बदलता है।
    """
    m = re.search(r"t\.me/\+([A-Za-z0-9_-]+)", invite_link)
    if m:
        return f"tg://join?invite={m.group(1)}"

    m2 = re.search(r"t\.me/joinchat/([A-Za-z0-9_-]+)", invite_link)
    if m2:
        return f"tg://join?invite={m2.group(1)}"

    m3 = re.search(r"t\.me/([A-Za-z0-9_]+)$", invite_link)
    if m3:
        return f"tg://resolve?domain={m3.group(1)}"

    return invite_link


def create_invite_payload() -> dict:
    expire_time = int(time.time()) + (EXPIRE_MINUTES * 60)
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/createChatInviteLink"
    payload = {
        "chat_id": CHANNEL_ID,
        "name": f"web_{int(time.time()) % 100000}",
        "expire_date": expire_time,
        "creates_join_request": True,
    }
    try:
        res = requests.post(url, json=payload, timeout=8).json()
        if res.get("ok") and res.get("result", {}).get("invite_link"):
            web_link = res["result"]["invite_link"]
            return {
                "ok": True,
                "web_link": web_link,
                "tg_link": to_tg_deep_link(web_link),
            }
    except Exception:
        pass

    return {
        "ok": False,
        "web_link": FALLBACK_LINK,
        "tg_link": to_tg_deep_link(FALLBACK_LINK),
    }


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
      overflow-x: hidden;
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
      border: none;
      cursor: pointer;
      font-size: 17px;
      font-weight: 700;
      padding: 16px;
      border-radius: 12px;
    }
    .btn:disabled { opacity: 0.7; cursor: wait; }
    .note { margin-top: 14px; font-size: 12px; color: #94a3b8; }

    /* Bottom Sheet Modal */
    .backdrop {
      position: fixed;
      inset: 0;
      background: rgba(0, 0, 0, 0.65);
      display: none;
      align-items: flex-end;
      justify-content: center;
      z-index: 999;
    }
    .backdrop.show { display: flex; }
    .sheet {
      width: 100%;
      max-width: 480px;
      background: #ffffff;
      color: #0f172a;
      border-top-left-radius: 20px;
      border-top-right-radius: 20px;
      padding: 20px 20px 28px;
      box-shadow: 0 -10px 30px rgba(0, 0, 0, 0.35);
      animation: slideUp 0.22s ease-out;
    }
    @keyframes slideUp {
      from { transform: translateY(100%); }
      to { transform: translateY(0); }
    }
    .sheet-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 6px;
    }
    .sheet-title {
      font-size: 18px;
      font-weight: 700;
      color: #0f172a;
      margin: 0 auto;
    }
    .close-btn {
      position: absolute;
      right: 18px;
      top: 16px;
      background: transparent;
      border: none;
      font-size: 22px;
      color: #475569;
      cursor: pointer;
      line-height: 1;
    }
    .sheet-sub {
      text-align: center;
      font-size: 13px;
      color: #475569;
      margin-bottom: 18px;
    }
    .sheet-btn {
      display: flex;
      align-items: center;
      justify-content: center;
      width: 100%;
      padding: 15px 16px;
      border-radius: 12px;
      font-size: 15px;
      font-weight: 700;
      text-decoration: none;
      border: none;
      cursor: pointer;
      margin-bottom: 10px;
    }
    .sheet-btn:last-child { margin-bottom: 0; }
    .btn-tg {
      background: #1d8ec7;
      color: #ffffff;
    }
    .btn-browser {
      background: #e2e8f0;
      color: #1e293b;
    }
    .btn-copy {
      background: #f1f5f9;
      color: #1e293b;
    }
    .toast {
      margin-top: 10px;
      text-align: center;
      font-size: 13px;
      font-weight: 600;
      color: #0f766e;
      min-height: 18px;
    }
  </style>
</head>
<body>
  <div class="card">
    <div class="badge">Official Telegram Channel</div>
    <img src="https://i.ibb.co/JR7nC1wn/IMG-20261128-WA0067.jpg" alt="Profile Photo" style="width: 96px; height: 96px; border-radius: 50%; object-fit: cover; margin: 0 auto 16px; display: block; border: 2px solid #24A1DE;" />

    <h1>दैनिक अपडेट्स और मार्केट एनालिसिस</h1>
    <p>नीचे दिए गए बटन पर क्लिक करें। आपका पर्सनल जॉइन लिंक तुरंत तैयार होकर खुल जाएगा।</p>
    <button id="subscribeBtn" type="button" class="btn">Subscribe to Channel</button>
    <div class="note">सुरक्षा के लिए प्रत्येक लिंक 1 मिनट के लिए मान्य है</div>
  </div>

  <!-- Bottom Sheet -->
  <div id="sheetBackdrop" class="backdrop" role="dialog" aria-modal="true">
    <div class="sheet" style="position: relative;">
      <button id="closeSheet" class="close-btn" type="button" aria-label="Close">&times;</button>
      <div class="sheet-title">Telegram didn't open?</div>
      <div class="sheet-sub">Tap a button below to join the channel:</div>

      <a id="openTgBtn" href="#" class="sheet-btn btn-tg">Open Telegram App</a>
      <a id="openBrowserBtn" href="#" target="_blank" rel="noopener noreferrer" class="sheet-btn btn-browser">Open in Web Browser</a>
      <button id="copyLinkBtn" type="button" class="sheet-btn btn-copy">Copy Invite Link</button>
      <div id="copyStatus" class="toast"></div>
    </div>
  </div>

  <script>
    const subscribeBtn = document.getElementById("subscribeBtn");
    const backdrop = document.getElementById("sheetBackdrop");
    const closeSheet = document.getElementById("closeSheet");
    const openTgBtn = document.getElementById("openTgBtn");
    const openBrowserBtn = document.getElementById("openBrowserBtn");
    const copyLinkBtn = document.getElementById("copyLinkBtn");
    const copyStatus = document.getElementById("copyStatus");

    let currentWebLink = "";
    let currentTgLink = "";

    function openModal(webLink, tgLink) {
      currentWebLink = webLink;
      currentTgLink = tgLink;
      openTgBtn.href = tgLink;
      openBrowserBtn.href = webLink;
      copyStatus.textContent = "";
      backdrop.classList.add("show");
    }

    function closeModal() {
      backdrop.classList.remove("show");
    }

    closeSheet.addEventListener("click", closeModal);
    backdrop.addEventListener("click", (e) => {
      if (e.target === backdrop) closeModal();
    });

    subscribeBtn.addEventListener("click", async () => {
      subscribeBtn.disabled = true;
      const originalText = subscribeBtn.textContent;
      subscribeBtn.textContent = "Generating Link...";
      copyStatus.textContent = "";

      if (typeof fbq === "function") {
        fbq("track", "Lead");
      }

      try {
        const res = await fetch("/api/invite", { cache: "no-store" });
        const data = await res.json();
        const webLink = data.web_link || "https://t.me/+7e5Q8udhisQ2OGM9";
        const tgLink = data.tg_link || webLink;

        openModal(webLink, tgLink);

        // सीधे Telegram ऐप खोलने का प्रयास (यदि इन-ऐप ब्राउज़र अनुमति दे)
        window.location.href = tgLink;
      } catch (err) {
        const fallback = "https://t.me/+7e5Q8udhisQ2OGM9";
        openModal(fallback, fallback);
      } finally {
        subscribeBtn.disabled = false;
        subscribeBtn.textContent = originalText;
      }
    });

    copyLinkBtn.addEventListener("click", async () => {
      if (!currentWebLink) return;
      try {
        await navigator.clipboard.writeText(currentWebLink);
        copyStatus.textContent = "Invite link copied!";
      } catch (_) {
        const tempInput = document.createElement("input");
        tempInput.value = currentWebLink;
        document.body.appendChild(tempInput);
        tempInput.select();
        document.execCommand("copy");
        document.body.removeChild(tempInput);
        copyStatus.textContent = "Invite link copied!";
      }
    });
  </script>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML_PAGE)


@app.route("/api/invite")
def api_invite():
    return jsonify(create_invite_payload())


# यदि कोई सीधे /join पर हिट करे तो भी काम करेगा
@app.route("/join")
def generate_and_redirect():
    data = create_invite_payload()
    return render_template_string(
        """
        <!DOCTYPE html>
        <html>
        <head>
          <meta name="viewport" content="width=device-width, initial-scale=1.0" />
          <script>
            window.location.replace({{ tg_link | tojson }});
            setTimeout(function () {
              window.location.href = {{ web_link | tojson }};
            }, 900);
          </script>
        </head>
        <body>
          <p>Opening Telegram... <a href="{{ web_link }}">Tap here if not redirected</a></p>
        </body>
        </html>
        """,
        tg_link=data["tg_link"],
        web_link=data["web_link"],
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
