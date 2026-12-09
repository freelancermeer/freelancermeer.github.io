"""24h test: fm-feed.xml shows only items whose release time has passed (newest first, last 60)."""
import json, datetime, os
B="https://freelancermeer.github.io"; D=os.path.dirname(os.path.abspath(__file__)); F="%a, %d %b %Y %H:%M:%S +0000"
now=datetime.datetime.now(datetime.timezone.utc)
due=[i for i in json.load(open(os.path.join(D,"schedule2.json"))) if datetime.datetime.fromisoformat(i["at"])<=now]
seed={"n":1000,"at":"2026-12-09T21:00:00+00:00","title":"Cozy living room"}
body="".join(f'<item><title>{i["title"]} ideas for small homes</title><link>{B}/t/{i["n"]}.html</link><guid isPermaLink="true">{B}/t/{i["n"]}.html</guid>'
  f'<description>{i["title"]} inspiration for small homes and apartments.</description>'
  f'<pubDate>{datetime.datetime.fromisoformat(i["at"]).strftime(F)}</pubDate><enclosure url="{B}/img/{i["n"]}.jpg" type="image/jpeg" length="0"/></item>\n'
  for i in reversed(([seed]+due)[-60:]))
open(os.path.join(D,"..","fm-feed.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Home ideas</title><link>{B}/</link><description>Home ideas</description>\n{body}</channel></rss>\n')
print(now.strftime("%H:%M"), "released", len(due))
