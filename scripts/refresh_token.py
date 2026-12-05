"""Instagramログインの長期トークン(60日)を延長して表示せずに返す。GitHub SecretsへはGH_PATがある時だけ書き戻す(workflow側)。
Facebookページのトークン(無期限)や、まだ空のSecretは延長不要なので何もしないで終わる。"""
import os, json, sys, urllib.request, urllib.parse
tok = os.environ.get("IG_TOKEN", "")
if not tok:
    print("Secretが空なので何もしません"); sys.exit(0)
try:
    q = urllib.parse.urlencode({"fields": "instagram_business_account", "access_token": tok})
    with urllib.request.urlopen("https://graph.facebook.com/v21.0/me?" + q, timeout=60) as r:
        if json.load(r).get("instagram_business_account"):
            print("Facebookページのトークン(無期限)なので延長不要"); sys.exit(0)
except urllib.error.HTTPError:
    pass
q = urllib.parse.urlencode({"grant_type": "ig_refresh_token", "access_token": tok})
try:
    with urllib.request.urlopen("https://graph.instagram.com/refresh_access_token?" + q, timeout=60) as r:
        d = json.load(r)
except urllib.error.HTTPError as e:
    sys.exit(f"延長に失敗 {e.code}: {e.read().decode()[:300]}")
print(f"::add-mask::{d['access_token']}")
with open(os.environ["GITHUB_OUTPUT"], "a") as f:
    f.write(f"token={d['access_token']}\n")
print("延長OK。残り日数:", int(d.get("expires_in", 0)) // 86400)
