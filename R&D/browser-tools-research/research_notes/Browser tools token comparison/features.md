# Playwright CLI secondary feature trial on Windows

Local 2026-12-31, UTC 2026-12-30. Requested researcher gpt-6.3-astra. Worker inherited parent model, effort unreported. Python timed each installed CLI invocation from process start to exit using perf_counter. Single observations include process overhead, concurrent work, tracing and video in parts. Use the separate controlled benchmark for performance conclusions.

@playwright/cli 0.1.27 with playwright-core 1.67.0-alpha-2026-12-17. Ran in %TEMP%/bt31/features with PLAYWRIGHT_BROWSERS_PATH set to %TEMP%/bt31/browsers and NO_UPDATE_NOTIFIER=1. Used loopback HTTP, ephemeral browser contexts and artificial values. Main run used cfg.json with browser.browserName set to chromium, headless true and action timeout 2200 ms. Fixture served Name, Enable, City, Save (joins values with hyphens), Ask (prompt), file, drag/drop, a pointer box and Fetch (POST hello to /api, returns local-result or displays offline on failure). The /two path changed only the title to Second. Inspected --help and open --help before the timed run.

## Outcomes

- Session and core. Rows 0–1 failed because the colon became part of the session name. Windows returned ENOENT for a daemon path ending in :features.err. The documented equals syntax worked on row 2. Snapshot, find and locator generation identified Name. The Save result was AdaBX-true-B after keyboard input, check, select and click. The next snapshot confirmed uncheck.
- Dialogs and action recorder. The page reported yes and then dismissed. Row 45 emitted two dialog.dismiss() handlers, including one for the accepted prompt. This generated script is not faithful. Inspect handlers before replay. Did not replay generated code.
- Upload. With video annotations, tracing and action recording enabled, x-pw-glass intercepted the file input click. The 2200 ms action timeout expired and upload then lacked a chooser. Rows 75–77 succeeded after recording stopped and the viewport changed. Output showed sample.txt. The single retry does not isolate the cause.
- Mouse. A drag ended in dragged, hover in over and double-click in double. Pointer down and up left up. Wheel yielded scrollY 100. A separate data drop yielded payload on a fresh page. The printed JS used an unquoted text/plain property, so copying it verbatim would give invalid JavaScript.
- Capture and DevTools. Console returned fixture ready, screenshot and PDF wrote files, width read 720. Trace and chaptered WebM wrote files. The trace ended before the POST actions, leaving its network file empty. Highlight, hide and annotation toggles returned success. No playback, visual fidelity review or overlay appearance check.
- WebMCP. List saw zero tools. Calling hello failed because no tool was registered. The fixture attempted registration only if navigator.modelContext.registerTool existed. The follow-up Chromium JSON probe reported typeof navigator.modelContext?.registerTool as undefined. No cross-browser conclusion.
- Network. Captured request 2, HTTP 200 POST, body hello, response local-result and headers. Routing yielded mock-result, removal and offline mode yielded offline, restoring online yielded local-result.
- Storage. Cookie, localStorage and sessionStorage showed respective values test, localvalue, sessvalue. Deletion emptied all three. Saving and loading restored the cookie and localStorage only. The three clears exited successfully.
- Emulation. All five matchMedia probes returned true for dark, reduce, active forced colors, more contrast and print. Clearing each returned success.

- Navigation and tabs. Created a second tab named Second, selected the first, closed the second and verified one Features tab. Goto, back, forward and reload returned Second, Features, Second and Second. run-code also returned Second.
- Engines. Chromium Headless Shell 160.0.8195.19 opened in 1597 ms. Firefox 162.0 opened in 3372 ms and WebKit 27.2 in 1260 ms. Each returned Features, a form snapshot and identifying browser data. Chromium ran the broader feature sample. Each features session closed.
- Skipped install, install-browser, persistent data deletion, session listing, attachment, detachment, close-all and kill-all due to the assigned isolated session. Dashboard and test debugger commands (show, pause-at, step-over, resume) were outside the headless fixture scope. No external sites, branded channels, private profiles, real authentication or mobile testing.

## File evidence

- features.png had 2082 bytes, magic 89504e47, dimensions (720, 480)
- features.pdf had 44820 bytes, magic 25504446
- features.webm had 507948 bytes, magic 1a45dfa3
- trace-1798650596905.trace had 251700 bytes, magic 7b227665
- trace-1798650596905.network had 0 bytes

## Actual command sequence

Prefix each row with ../node_modules/.bin/playwright-cli.cmd -s=features. Only the first two attempts used -s:features. Times in milliseconds. Refresh refs and port for any rerun.

~~~text
#   ms   exit  arguments
  0   388    1   open http://127.0.0.1:55860/ --config=cfg.json
  1   399    1   snapshot --raw
  2  1597    0   open http://127.0.0.1:55860/ --config=cfg.json
  3   474    0   snapshot --raw
  4   437    0   requests --help
  5   795    0   tracing-start
  6   688    0   recording-start
  7   806    0   video-start features.webm
  8  2797    0   video-chapter Forms
  9   588    0   video-show-actions
 10   503    0   find Name --raw
 11   440    0   generate-locator e3
 12  1053    0   fill e3 Ada
 13   924    0   press End
 14   914    0   keydown Shift
 15  1121    0   press B
 16  1256    0   keyup Shift
 17  1608    0   type X
 18  1837    0   check e5
 19  1466    0   select e7 B
 20  1544    0   click e8
 21   572    0   snapshot --raw
 22  1110    0   uncheck e5
 23  1422    0   click e9
 24  1021    0   dialog-accept yes
 25   509    0   snapshot --raw
 26  1174    0   click e9
 27  1192    0   dialog-dismiss
 28   685    0   snapshot --raw
 29  3271    1   click e11
 30   658    1   upload sample.txt
 31   456    0   snapshot --raw
 32  2687    0   drag e12 e13
 33   768    0   snapshot --raw
 34  1342    0   hover e14
 35  1763    0   dblclick e14
 36   501    0   snapshot --raw
 37   991    0   mousemove 50 100
 38  1241    0   mousedown
 39  1015    0   mouseup
 40  1206    0   mousewheel 0 100
 41  1262    0   eval window.scrollY --raw
 42  1080    0   eval document.getElementById('box').textContent --raw
 43  1426    0   video-hide-actions
 44   543    0   video-stop
 45   561    0   recording-stop
 46   633    0   tracing-stop
 47   567    0   resize 720 480
 48  1174    0   eval window.innerWidth --raw
 49   556    0   screenshot --filename=features.png
 50   877    0   pdf --filename=features.pdf
 51   611    0   highlight e3
 52   610    0   highlight --hide
 53   570    0   console --raw
 54   825    0   webmcp-list --raw
 55   608    1   webmcp-call hello --raw
 56  1518    0   click e10
 57   683    0   requests --raw
 58   954    0   eval document.querySelector('output').textContent --raw
 59   519    0   route **/api --body=mock-result
 60   921    0   route-list --raw
 61  1614    0   click e10
 62  1024    0   eval document.querySelector('output').textContent --raw
 63   910    0   unroute **/api
 64   468    0   network-state-set offline
 65  1567    0   click e10
 66  2057    0   eval document.querySelector('output').textContent --raw
 67   905    0   network-state-set online
 68  1844    0   click e10
 69  1912    0   eval document.querySelector('output').textContent --raw
 70  1017    0   request 2 --raw
 71   686    0   request-headers 2 --raw
 72  1077    0   request-body 2 --raw
 73   709    0   response-headers 2 --raw
 74  1003    0   response-body 2 --raw
 75  1143    0   click e11
 76  1151    0   upload sample.txt
 77   853    0   snapshot --raw
 78   873    0   cookie-set theme test
 79   561    0   cookie-get theme --raw
 80   626    0   localstorage-set local localvalue
 81   850    0   localstorage-get local --raw
 82   892    0   sessionstorage-set session sessvalue
 83   933    0   sessionstorage-get session --raw
 84   556    0   state-save state.json
 85   773    0   cookie-delete theme
 86   534    0   localstorage-delete local
 87   468    0   sessionstorage-delete session
 88   739    0   cookie-list --raw
 89   560    0   localstorage-list --raw
 90   510    0   sessionstorage-list --raw
 91   571    0   state-load state.json
 92   505    0   cookie-list --raw
 93   464    0   localstorage-list --raw
 94   427    0   sessionstorage-list --raw
 95   905    0   cookie-clear
 96   480    0   localstorage-clear
 97   370    0   sessionstorage-clear
 98   423    0   set-color-scheme dark
 99   419    0   set-reduced-motion reduce
100   418    0   set-forced-colors active
101   605    0   set-contrast more
102   363    0   set-media print
103   886    0   eval matchMedia('(prefers-color-scheme:dark)').matches --raw
104  1039    0   eval matchMedia('(prefers-reduced-motion:reduce)').matches --raw
105  1019    0   eval matchMedia('(forced-colors:active)').matches --raw
106   909    0   eval matchMedia('(prefers-contrast:more)').matches --raw
107  1035    0   eval matchMedia('print').matches --raw
108   720    0   clear-color-scheme
109   731    0   clear-reduced-motion
110   544    0   clear-forced-colors
111   513    0   clear-contrast
112   416    0   clear-media
113   584    0   tab-new http://127.0.0.1:55860/two
114   425    0   tab-list --raw
115   431    0   tab-select 0
116   430    0   tab-close 1
117   449    0   tab-list --raw
118   517    0   goto http://127.0.0.1:55860/two
119   472    0   go-back
120   470    0   go-forward
121   454    0   reload
122   966    0   run-code "async page => await page.title()" --raw
123   766    0   close
124  3372    0   open http://127.0.0.1:55860/ --browser=firefox
125   590    0   snapshot --raw
126  1091    0   eval navigator.userAgent --raw
127  1043    0   close
128  1260    0   open http://127.0.0.1:55860/ --browser=webkit
129   424    0   snapshot --raw
130   930    0   eval navigator.userAgent --raw
131   498    0   close
132  1363    0   open http://127.0.0.1:55860/ --config=cfg.json
133   914    0   eval "typeof navigator.modelContext?.registerTool" --json
134   947    0   drop e13 --data=text/plain=payload
135   889    0   eval document.querySelector('output').textContent --raw
136   495    0   close
~~~
