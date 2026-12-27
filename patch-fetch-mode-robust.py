#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply the Fetch Mode robustness fix onto the byte-exact Oct 13 Ginger page.
Design/content unchanged; only mic handling + reconnect + deep link added.
Targets index.html, ginger.html, gingerv3.html (byte-identical Ginger card)."""
import io, sys, shutil, os, datetime

FILES = ["index.html", "ginger.html", "gingerv3.html"]

REPL = []

# 1. CSS: add #lk-talk style (base)
REPL.append((
    "cursor:pointer;}lemon-slice-widget{transition:transform .25s ease;display:none;}",
    "cursor:pointer;}#lk-talk{display:none;width:100%;padding:12px;margin-top:8px;"
    "border-radius:999px;border:none;background:#1a7a3c;color:#fff;font-size:15px;"
    "font-weight:600;cursor:pointer;}lemon-slice-widget{transition:transform .25s ease;display:none;}",
))

# 2. body: add Tap to Talk button after End Call
REPL.append((
    '<button id="lk-end">End Call</button>',
    '<button id="lk-end">End Call</button><button id="lk-talk" style="display:none">Tap to Talk</button>',
))

# 3. only play Kate's audio, not other visitors
REPL.append((
    "else if(track.kind==='audio'){var a=track.attach();",
    "else if(track.kind==='audio'&&!/^(visitor|library)-/.test((participant&&participant.identity)||'')){var a=track.attach();",
))

# 4. Disconnected -> auto-reconnect (up to 3x) instead of bouncing to promo
REPL.append((
    "lkRoom.on(LivekitClient.RoomEvent.Disconnected,function(){lkRoom=null;document.getElementById('lk-stage').style.display='none';document.getElementById('promo-main').style.display='block';document.getElementById('lk-end').style.display='none';});",
    "lkRoom.on(LivekitClient.RoomEvent.Disconnected,function(){lkRoom=null;if(document.getElementById('lk-stage').style.display!=='none'){lkStatus('Reconnecting\u2026');document.getElementById('lk-end').style.display='block';if((window.__recon=(window.__recon||0)+1)<=3){setTimeout(function(){if(!lkRoom&&document.getElementById('lk-stage').style.display!=='none'){try{startKate();}catch(e){}}},1500);}else{window.__recon=0;document.getElementById('lk-stage').style.display='none';document.getElementById('promo-main').style.display='block';document.getElementById('lk-end').style.display='none';}}else{document.getElementById('lk-end').style.display='none';}});",
))

# 5. mic non-fatal + connected status + reset recon + revert-to-promo only on real connect error
REPL.append((
    "var mic=await LivekitClient.createLocalAudioTrack();\n"
    "await lkRoom.localParticipant.publishTrack(mic);\n"
    "lkStatus('Connected \u2014 Kate TruLove (AmericasBestLenders.com) is on.');\n"
    "document.getElementById('lk-end').style.display='block';}catch(e){lkStatus('Could not connect: '+e.message);}}",
    "var mic=null;try{mic=await LivekitClient.createLocalAudioTrack();}catch(e){mic=null;}\n"
    "if(mic){try{await lkRoom.localParticipant.publishTrack(mic);}catch(e){mic=null;}}\n"
    "var _tb=document.getElementById('lk-talk');if(_tb)_tb.style.display=mic?'none':'block';\n"
    "lkStatus('Connected \u2014 Kate TruLove (AmericasBestLenders.com) is on.');\n"
    "window.__recon=0;document.getElementById('lk-end').style.display='block';}catch(e){lkStatus('Could not connect: '+e.message);document.getElementById('lk-stage').style.display='none';document.getElementById('promo-main').style.display='block';}}",
))

# 6. deep link ?mode=fetch auto-start
REPL.append((
    "document.getElementById('start-buddy-avatar').addEventListener('click',startKate);",
    "document.getElementById('start-buddy-avatar').addEventListener('click',startKate);"
    "/* Deep link: /ginger?mode=fetch auto-starts Fetch Mode (used by ABL live-chat launcher) */"
    "(function(){try{var q=new URLSearchParams(location.search);var m=(q.get('mode')||'').toLowerCase();"
    "if(m==='fetch'||m==='live'||m==='call'){var go=function(){setTimeout(function(){try{startKate();}catch(e){}},400);};"
    "if(document.readyState==='complete'){go();}else{window.addEventListener('load',go);}}}catch(e){}})();",
))

# 7. Tap to Talk handler
REPL.append((
    "document.getElementById('lk-end').addEventListener('click',async function(){if(lkRoom){await lkRoom.disconnect();lkRoom=null;}});",
    "document.getElementById('lk-end').addEventListener('click',async function(){if(lkRoom){await lkRoom.disconnect();lkRoom=null;}});"
    "document.getElementById('lk-talk').addEventListener('click',async function(){try{var m=await LivekitClient.createLocalAudioTrack();"
    "await lkRoom.localParticipant.publishTrack(m);lkStatus('Connected \u2014 Kate TruLove (AmericasBestLenders.com) is on.');"
    "document.getElementById('lk-talk').style.display='none';}catch(e){lkStatus('Mic still blocked: '+e.message);}});",
))

stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
for f in FILES:
    with io.open(f, "r", encoding="utf-8") as fh:
        src = fh.read()
    orig = src
    for i, (old, new) in enumerate(REPL, 1):
        c = src.count(old)
        if c != 1:
            print("ABORT %s: replacement %d matched %d times (expected 1)" % (f, i, c))
            sys.exit(1)
        src = src.replace(old, new)
    shutil.copy(f, f + ".bak-robust-" + stamp)
    with io.open(f, "w", encoding="utf-8") as fh:
        fh.write(src)
    print("OK %s: %d -> %d bytes (backup .bak-robust-%s)" % (f, len(orig.encode('utf-8')), len(src.encode('utf-8')), stamp))
print("DONE")
