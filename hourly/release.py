"""Website-side release: albato-cat-test.xml shows only items whose time has come (newest first)."""
import json, datetime, os
B="https://freelancermeer.github.io"; D=os.path.dirname(os.path.abspath(__file__))
now=datetime.datetime.now(datetime.timezone.utc)
due=[i for i in json.load(open(os.path.join(D,"schedule.json"))) if datetime.datetime.fromisoformat(i["at"])<=now]
F="%a, %d %b %Y %H:%M:%S +0000"
body="".join(f'<item><title>{i["title"]}</title><link>{B}/t/{i["n"]}.html</link><guid isPermaLink="true">{B}/t/{i["n"]}.html</guid>'
  f'<description>{i["title"]} - hourly Albato test pin.</description><category>{i["board"]}</category>'
  f'<pubDate>{datetime.datetime.fromisoformat(i["at"]).strftime(F)}</pubDate><enclosure url="{B}/img/{i["n"]}.jpg" type="image/jpeg" length="0"/></item>\n'
  for i in reversed(due[-60:]))
if not body:
    body=f'<item><title>Board field test #3730</title><link>{B}/t/3730.html</link><guid isPermaLink="true">{B}/t/3730.html</guid><description>Board field test.</description><category>870109659197752508</category><pubDate>Wed, 09 Dec 2026 06:00:00 +0000</pubDate><enclosure url="{B}/img/3730.jpg" type="image/jpeg" length="0"/></item>\n'
open(os.path.join(D,"..","albato-cat-test.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Hourly test</title><link>{B}/</link><description>Hourly release test</description>\n{body}</channel></rss>\n')
print(now.strftime("%H:%M"), "released", len(due))
