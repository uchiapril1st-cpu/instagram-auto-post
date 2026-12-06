"""毎朝のSNS自動点検(APIキー不要)。
1) YouTube 4チャンネルの公開RSSで、直近26時間に決まった本数が公開されたか
2) ai-tasks/schedule_end.json の予約最終日まで、残り5日を切っていないか
問題があれば標準出力に⚠️行を出し、終了コード1(→ワークフローがIssueを作る)。
再生数などの数字は扱わない・出さない。"""
import json, sys, urllib.request, xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone, date

JST = timezone(timedelta(hours=9))
now = datetime.now(timezone.utc)
today = now.astimezone(JST).date()

CHANNELS = {  # 名前: (チャンネルID, 直近26時間の最低本数)
    "YouTube Part1": ("UCZl-LosrN2ZxdWpCJdfqRkw", 2),
    "YouTube 言い換え": ("UCUdw0WJybP8M-oDNsNbw6Ow", 1),
    "YouTube 繊細さん": ("UCZy5XsZpyyrbghmNxYq-w_w", 1),
    "YouTube USCPA": ("UClha025zUqTJTJyCodPdWkA", 1),
}
NS = {"a": "http://www.w3.org/2005/Atom"}
lines, bad = [], False

for name, (cid, need) in CHANNELS.items():
    try:
        req = urllib.request.Request(
            f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}",
            headers={"User-Agent": "Mozilla/5.0"})
        root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
        n = 0
        for e in root.findall("a:entry", NS):
            t = datetime.fromisoformat(e.find("a:published", NS).text)
            if now - t <= timedelta(hours=26):
                n += 1
        ok = n >= need
        lines.append(f"{'OK' if ok else '⚠️'} {name}: 昨日の公開 {'あり' if ok else 'もれ'}")
        bad |= not ok
    except Exception as ex:
        lines.append(f"⚠️ {name}: 確認できず ({type(ex).__name__})")
        bad = True

ends = json.load(open("ai-tasks/schedule_end.json", encoding="utf-8"))
for name, d in ends.items():
    if name.startswith("_"):
        continue
    left = (date.fromisoformat(d) - today).days
    ok = left >= 5
    lines.append(f"{'OK' if ok else '⚠️'} {name}: 予約は{d[5:].replace('-', '/')}まで(残り{left}日)")
    bad |= not ok

print("\n".join(lines))
open("sns_check_result.md", "w", encoding="utf-8").write(
    f"SNS自動点検 {today}\n\n" + "\n".join(f"- {l}" for l in lines) + "\n")
sys.exit(1 if bad else 0)
