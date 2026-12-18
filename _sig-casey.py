# Casey's signature choices. Run through _sig-gen.py (it execs this file), which writes sig/casey.html
# and ~/BuddySystem/Casey-Email-Signature.html. Casey signs his own name from the shared store inbox,
# so the page tells him to pick his signature per email and leave the inbox's defaults alone.
import re as _re

CASEY = dict(name="Casey Conn", phone="(954)&nbsp;604-0823", tel="+19546040823", email="peakpetsupply@gmail.com")
IMG = "https://www.peakpetsupply.com/fetch/brand/email/"
F = "font-family:Arial,Helvetica,sans-serif;"

def _contact(c, ink, site):
    return (f'<div><a href="tel:{c["tel"]}" style="color:{ink};text-decoration:none;">{c["phone"]}</a></div>'
            f'<div><a href="mailto:{c["email"]}" style="color:{ink};text-decoration:none;">{c["email"]}</a></div>'
            f'<div><a href="https://www.peakpetsupply.com/" style="color:{site};text-decoration:none;font-weight:bold;">peakpetsupply.com</a></div>')

# Casey's pick (Dec 17): the pine card's colours, the "IT & Systems" title and the clean Fetch branding
# (wordmark, "a CSD Labs product" and the Fetch line).
OPTIONS = [
    dict(key="final", label="", blurb="", title="IT &amp; Systems",
         sig=lambda c, t: f'''<table role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="#23302C" style="border-collapse:separate;background:#23302C;border-radius:14px;{F}">
  <tr>
    <td style="vertical-align:middle;padding:20px 22px 20px 26px;">
      <img src="{IMG}fetch-wordmark-sand.png" alt="Fetch" width="101" height="42" style="display:block;border:0;outline:none;text-decoration:none;color:#F4E7D1;">
      <div style="font-size:10.5px;letter-spacing:.6px;color:#E8865C;margin-top:7px;{F}">a&nbsp;CSD&nbsp;Labs&nbsp;product</div>
    </td>
    <td style="vertical-align:middle;padding:18px 28px 18px 0;">
      <div style="border-left:2px solid #B9532E;padding-left:22px;font-size:13px;line-height:1.6;color:#F4E7D1;{F}">
        <div style="font-size:16px;font-weight:bold;color:#F4E7D1;">{c["name"]}</div>
        <div style="color:#C9A77A;padding-bottom:6px;">{t}&nbsp;&middot;&nbsp;Peak Pet Supply</div>
        {_contact(c, "#F4E7D1", "#C9A77A")}
        <div style="padding-top:6px;font-size:12px;font-style:italic;color:#C9A77A;">Fetch gives you your time back.</div>
      </div>
    </td>
  </tr>
</table>'''),
]

_dummy = PAGE.format(first="X", sig="", raw="", signame="X", defaults="")
_style = _re.search(r"<style>.*?</style>", _dummy, _re.S).group(0)
_style = _style.replace("</style>", "  .opt{margin-top:34px}\n  .opt h2{font-size:18px;margin:0 0 2px;color:var(--navy)}\n  .opt .why{font-size:14px;color:var(--slate);margin:0 0 12px}\n  .opt .ttl{font-size:13px;color:var(--slate);margin:8px 0 0}\n</style>")

blocks = []
for o in OPTIONS:
    sig = o["sig"](CASEY, o["title"])
    blocks.append(f'''  <section class="opt" id="{o["key"]}">
    <div class="sigbox">
<!-- ===== SIGNATURE START ===== -->
{sig}
<!-- ===== SIGNATURE END ===== -->
    </div>
    <div class="copyrow">
      <button class="copy" type="button">Copy signature</button>
      <span class="status">One click copies the whole block.</span>
    </div>
    <details>
      <summary>Raw HTML</summary>
      <textarea readonly onclick="this.select()">{raw_sig(sig)}</textarea>
    </details>
  </section>''')

CASEY_PAGE = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Casey's email signature — Peak Pet Supply</title>
<link rel="icon" href="/fetch/icons/fetch-32.png">
{_style}
</head>
<body>
<div class="wrap">
  <div class="eyebrow">Peak Pet Supply</div>
  <h1>Casey's email signature</h1>
  <p class="sub">Your signature for writing from the store inbox under your own name. Click the copy button, then paste it into Gmail (steps below). The Fetch mark loads from peakpetsupply.com, so there's nothing to attach.</p>
{chr(10).join(blocks)}

  <div class="label">Put it in Gmail (about 2 minutes)</div>
  <ol>
    <li>In the store inbox on a computer, click the <strong>⚙ gear</strong> (top right) → <strong>See all settings</strong>. You'll be on the <strong>General</strong> tab.</li>
    <li>Scroll down to <strong>Signature</strong> → click <strong>Create new</strong> → name it <strong>Casey</strong> → <strong>Create</strong>.</li>
    <li>Click into the empty signature box and paste (<code>⌘V</code> / <code>Ctrl+V</code>). The pictures and layout come across as-is.</li>
    <li>Leave <strong>Signature defaults</strong> as they are, so Matt, Jaime and Amber keep theirs.</li>
    <li>Scroll to the bottom and click <strong>Save Changes</strong>.</li>
    <li>When you write an email, click the <strong>pen icon</strong> at the bottom of the message and choose <strong>Casey</strong>.</li>
  </ol>
  <p class="note">If a copy button doesn't work in your browser: click inside that box, press <code>⌘A</code> to select it, then <code>⌘C</code>.</p>
</div>
<script>
(function(){{
  Array.prototype.forEach.call(document.querySelectorAll('.opt'),function(opt){{
    var box=opt.querySelector('.sigbox'),btn=opt.querySelector('.copy'),st=opt.querySelector('.status');
    function done(ok,msg){{st.textContent=msg;st.className='status'+(ok?' ok':'');}}
    function fallback(){{
      var r=document.createRange();r.selectNodeContents(box);
      var s=window.getSelection();s.removeAllRanges();s.addRange(r);
      var ok=false;try{{ok=document.execCommand('copy');}}catch(e){{}}
      s.removeAllRanges();
      done(ok, ok?'Copied. Now paste it into Gmail.':'Couldn\\u2019t copy automatically. Select the box and copy by hand.');
    }}
    btn.addEventListener('click',function(){{
      var h=box.innerHTML.replace(/<!--[\\s\\S]*?-->/g,'').trim(), t=box.innerText.trim();
      if(navigator.clipboard&&window.ClipboardItem){{
        try{{
          navigator.clipboard.write([new ClipboardItem({{'text/html':new Blob([h],{{type:'text/html'}}),'text/plain':new Blob([t],{{type:'text/plain'}})}})])
            .then(function(){{done(true,'Copied. Now paste it into Gmail.');}},fallback);
          return;
        }}catch(e){{}}
      }}
      fallback();
    }});
  }});
}})();
</script>
</body>
</html>
'''
(repo/"sig"/"casey.html").write_text(CASEY_PAGE)
(buddy/"Casey-Email-Signature.html").write_text(CASEY_PAGE)
print("wrote casey")
