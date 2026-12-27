#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fetch Mode: make End Call intentional (don't auto-reconnect after a manual end)."""
import io, sys, shutil, datetime
FILES = ["index.html", "ginger.html", "gingerv3.html"]
REPL = [
 # E1 - End button: mark intentional end + return to promo
 ("document.getElementById('lk-end').addEventListener('click',async function(){if(lkRoom){await lkRoom.disconnect();lkRoom=null;}});",
  "document.getElementById('lk-end').addEventListener('click',async function(){window.__endIntended=true;if(lkRoom){try{await lkRoom.disconnect();}catch(e){}lkRoom=null;}document.getElementById('lk-stage').style.display='none';document.getElementById('promo-main').style.display='block';document.getElementById('lk-end').style.display='none';});"),
 # E2 - Disconnected: skip reconnect when the end was intentional
 ("lkRoom.on(LivekitClient.RoomEvent.Disconnected,function(){lkRoom=null;if(document.getElementById('lk-stage').style.display!=='none'){",
  "lkRoom.on(LivekitClient.RoomEvent.Disconnected,function(){lkRoom=null;if(window.__endIntended){window.__endIntended=false;document.getElementById('lk-end').style.display='none';return;}if(document.getElementById('lk-stage').style.display!=='none'){"),
 # E3 - startKate resets the flag
 ("async function startKate(){try{var w=document.querySelector('lemon-slice-widget');if(w){w.setAttribute('controlled-widget-state','minimized');}",
  "async function startKate(){window.__endIntended=false;try{var w=document.querySelector('lemon-slice-widget');if(w){w.setAttribute('controlled-widget-state','minimized');}"),
]
stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
for f in FILES:
    with io.open(f, "r", encoding="utf-8") as fh:
        src = fh.read()
    for i, (old, new) in enumerate(REPL, 1):
        c = src.count(old)
        if c != 1:
            print("ABORT %s: repl %d matched %d (expected 1)" % (f, i, c)); sys.exit(1)
        src = src.replace(old, new)
    shutil.copy(f, f + ".bak-endcall-" + stamp)
    with io.open(f, "w", encoding="utf-8") as fh:
        fh.write(src)
    print("OK %s -> %d bytes" % (f, len(src.encode('utf-8'))))
print("DONE")
