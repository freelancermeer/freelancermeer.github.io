"""24h test: fm-feed.xml shows only items whose release time has passed (newest first, last 60)."""
import json, datetime, os
B="https://freelancermeer.github.io"; D=os.path.dirname(os.path.abspath(__file__)); F="%a, %d %b %Y %H:%M:%S +0000"
now=datetime.datetime.now(datetime.timezone.utc)
due=[i for i in json.load(open(os.path.join(D,"schedule2.json"))) if datetime.datetime.fromisoformat(i["at"])<=now]
seed={"n":650,"at":"2026-12-09T21:00:00+00:00","title":"Cozy living room"}
body="".join(f'<item><title>{i["title"]} ideas for small homes</title><link>{B}/t/{i["n"]}.html</link><guid isPermaLink="true">{B}/t/{i["n"]}.html</guid>'
  f'<description>{i["title"]} inspiration for small homes and apartments.</description>'
  f'<pubDate>{datetime.datetime.fromisoformat(i["at"]).strftime(F)}</pubDate><enclosure url="{B}/img/{i["n"]}.jpg" type="image/jpeg" length="0"/></item>\n'
  for i in reversed(([seed]+due)[-60:]))
webp='<item><title>25+ Fulani Braids for Black Women: Classic Center Part Ideas</title><link>https://lisamonroe.website/71-fulani-braids-for-black-women/#look-1</link><guid isPermaLink="false">webp-test-1</guid><description>WebP test pin: classic Fulani braids with a clean center part.</description><pubDate>Thu, 10 Dec 2026 19:27:00 +0000</pubDate><enclosure url="https://lisamonroe.website/pins/001-71-fulani-braids-for-black-women/00001.webp" type="image/webp" length="0"/></item>\n'
open(os.path.join(D,"..","fm-feed.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Home ideas</title><link>{B}/</link><description>Home ideas</description>\n{webp}{body}</channel></rss>\n')
print(now.strftime("%H:%M"), "released", len(due))
