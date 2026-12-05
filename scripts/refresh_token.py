"""長期トークン(60日)を延長して表示せずに返す。GitHub SecretsへはGH_PATがある時だけ書き戻す(workflow側)。"""
import os, json, sys, urllib.request, urllib.parse
q = urllib.parse.urlencode({"grant_type": "ig_refresh_token", "access_token": os.environ["IG_TOKEN"]})
try:
    with urllib.request.urlopen("https://graph.instagram.com/refresh_access_token?" + q, timeout=60) as r:
        d = json.load(r)
except urllib.error.HTTPError as e:
    sys.exit(f"延長に失敗 {e.code}: {e.read().decode()[:300]}")
print(f"::add-mask::{d['access_token']}")
with open(os.environ["GITHUB_OUTPUT"], "a") as f:
    f.write(f"token={d['access_token']}\n")
print("延長OK。残り日数:", int(d.get("expires_in", 0)) // 86400)
