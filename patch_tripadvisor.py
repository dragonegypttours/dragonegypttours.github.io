#!/usr/bin/env python3
"""One-off: add the TripAdvisor rating block to the testimonials section of the
Chinese and English home pages. Idempotent - skips a page that already has it."""
import pathlib
import sys

LISTING = ("https://www.tripadvisor.com/Attraction_Review-g294202-d34865122-"
           "Reviews-Dragon_Egypt_Tours-Giza_Giza_Governorate.html")
LOGO = ("https://www.tripadvisor.com/img/cdsi/img2/branding/v2/"
        "Tripadvisor_lockup_horizontal_secondary_registered-11900-2.svg")

BLOCK = """<div class="card" id="ta-card" style="margin-top:16px;display:flex;align-items:center;gap:18px;flex-wrap:wrap">
  <div id="TA_cdsratingsonlynarrow3486" class="TA_cdsratingsonlynarrow" style="display:none">
    <ul id="TaBq0mHRq3486" class="taLnk"><li><a target="_blank" rel="noopener" href="%(listing)s"><img src="%(logo)s" alt="Tripadvisor"></a></li></ul>
  </div>
  <p class="hint" id="ta-line" style="margin:0;max-width:36em">%(initial)s</p>
</div>
<script>
(function(){
  var w=document.getElementById('TA_cdsratingsonlynarrow3486');
  var line=document.getElementById('ta-line');
  if(!w||!line) return;
  var listing='%(listing)s';
  function sync(){
    var b=w.querySelector('.cdsRating .ui_bubble_rating');
    if(!b) return;
    var rated=b.className.indexOf('bubble_0')<0;
    w.style.display=rated?'':'none';
    line.innerHTML=rated
      ? %(rated_js)s
      : %(none_js)s;
  }
  new MutationObserver(sync).observe(w,{childList:true,subtree:true});
  setTimeout(sync,3000); setTimeout(sync,9000);
})();
</script>
<script async src="https://www.jscache.com/wejs?wtype=cdsratingsonlynarrow&uniq=3486&locationId=34865122&lang=%(lang)s&border=true&display_version=2"></script>
"""

ZH = dict(
    lang="zh",
    initial='<a href="%s" target="_blank" rel="noopener">\u5728 TripAdvisor\uff08\u732b\u9014\u9e70\uff09\u67e5\u770b\u6216\u5199\u4e0b\u8bc4\u4ef7</a>' % LISTING,
    rated_js="'\u6211\u4eec\u5728 TripAdvisor\uff08\u732b\u9014\u9e70\uff09\u4e0a\u7684\u8bc4\u5206\uff0c\u4f1a\u8ddf\u7740 TripAdvisor \u4e0a\u7684\u8bc4\u4ef7\u81ea\u52a8\u66f4\u65b0\u3002<a href=\"'+listing+'\" target=\"_blank\" rel=\"noopener\">\u5728 TripAdvisor \u67e5\u770b\u5168\u90e8\u8bc4\u4ef7</a>'",
    none_js="'\u8fd8\u6ca1\u6709 TripAdvisor \u8bc4\u4ef7\u3002\u5982\u679c\u60a8\u53c2\u52a0\u8fc7\u6211\u4eec\u7684\u884c\u7a0b\uff0c<a href=\"'+listing+'\" target=\"_blank\" rel=\"noopener\">\u6b22\u8fce\u5728 TripAdvisor \u5199\u4e0b\u7b2c\u4e00\u6761\u8bc4\u4ef7</a>\u3002'",
)

EN = dict(
    lang="en_US",
    initial='<a href="%s" target="_blank" rel="noopener">Read or write a review on TripAdvisor</a>' % LISTING,
    rated_js="'Our rating on TripAdvisor. It updates by itself as reviews are posted. <a href=\"'+listing+'\" target=\"_blank\" rel=\"noopener\">See all our reviews on TripAdvisor</a>'",
    none_js="'No TripAdvisor reviews yet. If you have travelled with us, <a href=\"'+listing+'\" target=\"_blank\" rel=\"noopener\">be the first to write one on TripAdvisor</a>.'",
)

PAGES = [("index.html", ZH), ("en/index.html", EN)]


def main():
    changed = []
    for path, lang in PAGES:
        p = pathlib.Path(path)
        if not p.exists():
            print("missing:", path)
            continue
        s = p.read_text(encoding="utf-8")
        if "TA_cdsratingsonlynarrow3486" in s:
            print("already has the block:", path)
            continue
        if 'id="testimonials"' not in s:
            print("no testimonials section:", path)
            continue
        i = s.index('id="testimonials"')
        j = s.index("</section>", i)
        k = s.rindex("</div>", i, j)
        block = BLOCK % dict(listing=LISTING, logo=LOGO, **lang)
        p.write_text(s[:k] + block + s[k:], encoding="utf-8")
        changed.append(path)
        print("patched:", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
