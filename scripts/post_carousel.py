"""images/daily/<今日(JST)>/<account>/ のJPG(最大5枚)をInstagramにカルーセル投稿する。
reel.mp4 があればリール投稿する(画像より優先)。DRY_RUN=1 なら公開せず準備だけ確認。
caption.txt があれば本文に使う。画像・本文はこのスクリプトでは作らない。
トークンは2種類どちらでも動く:
 - Facebookページのトークン(ページにInstagramをつないだもの・無期限) → graph.facebook.com
 - Instagramログインの長期トークン(60日) → graph.instagram.com"""
import os, sys, json, time, datetime, urllib.request, urllib.parse

API = "https://graph.facebook.com/v21.0"
account = sys.argv[1]                      # hsp / uscpa
token = os.environ["IG_TOKEN"]
repo = os.environ["GITHUB_REPOSITORY"]    # owner/repo
branch = os.environ.get("BRANCH", "main")
today_jst = (datetime.datetime.utcnow() + datetime.timedelta(hours=9)).strftime("%Y-%m-%d")
day = os.environ.get("POST_DATE") or today_jst
folder = f"images/daily/{day}/{account}"

def call(method, path, **params):
    params["access_token"] = token
    data = urllib.parse.urlencode(params).encode()
    url = f"{API}/{path}"
    req = urllib.request.Request(url, data=data) if method == "POST" else urllib.request.Request(url + "?" + data.decode())
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if path == "me" and API.endswith("facebook.com/v21.0"):
            return None
        sys.exit(f"API error {e.code}: {e.read().decode()[:500]}")

if not os.path.isdir(folder):
    print(f"{folder} がないので今日は投稿しません"); sys.exit(0)
files = sorted(f for f in os.listdir(folder) if f.lower().endswith((".jpg", ".jpeg")))[:5]
reel = os.path.exists(f"{folder}/reel.mp4")   # reel.mp4 があればリールとして投稿(画像より優先)
if reel: files = ["reel.mp4"]
elif len(files) < 2:
    sys.exit(f"JPGが{len(files)}枚です(カルーセルは2枚以上)")
caption = open(f"{folder}/caption.txt", encoding="utf-8").read().strip() if os.path.exists(f"{folder}/caption.txt") else ""
if caption.count("#") > 5:
    sys.exit("ハッシュタグが5個を超えています")

me = call("GET", "me", fields="instagram_business_account{id,username}")
if me and me.get("instagram_business_account"):
    ig = me["instagram_business_account"]
    uid, uname = ig["id"], ig.get("username")
else:
    API = "https://graph.instagram.com/v21.0"
    me = call("GET", "me", fields="user_id,username")
    uid, uname = me.get("user_id") or me["id"], me.get("username")
print("account:", uname, "/", day, "/", files)

# 二重投稿防止: 同じ日(日本時間)にすでに投稿があれば何もしない
recent = call("GET", f"{uid}/media", fields="timestamp", limit="5").get("data", [])
for m in recent:
    t = datetime.datetime.strptime(m["timestamp"][:19], "%Y-%m-%dT%H:%M:%S") + datetime.timedelta(hours=9)
    if t.strftime("%Y-%m-%d") == today_jst and os.environ.get("FORCE") != "1" and os.environ.get("DRY_RUN") != "1":
        print(f"今日({today_jst})はすでに投稿済みなので、二重投稿しません"); sys.exit(0)

def raw(f):
    return f"https://raw.githubusercontent.com/{repo}/{branch}/{urllib.parse.quote(folder + '/' + f)}"

if reel:
    parent = call("POST", f"{uid}/media", media_type="REELS", video_url=raw("reel.mp4"), caption=caption, share_to_feed="true")["id"]
    children = None
else:
    children = []
for f in (files if children is not None else []):
    url = f"https://raw.githubusercontent.com/{repo}/{branch}/{urllib.parse.quote(folder + '/' + f)}"
    children.append(call("POST", f"{uid}/media", image_url=url, is_carousel_item="true")["id"])
if children is not None:
    parent = call("POST", f"{uid}/media", media_type="CAROUSEL", children=",".join(children), caption=caption)["id"]
for _ in range(60):
    st = call("GET", parent, fields="status_code").get("status_code")
    if st == "FINISHED": break
    if st == "ERROR": sys.exit("Instagram側の処理でエラー")
    time.sleep(10)
if os.environ.get("DRY_RUN") == "1":
    print("テストのみ: Instagram側の準備OK。公開はしません"); sys.exit(0)
res = call("POST", f"{uid}/media_publish", creation_id=parent)
print("投稿完了 media_id:", res.get("id"))
