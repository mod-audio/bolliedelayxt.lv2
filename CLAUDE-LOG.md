# CLAUDE-LOG — mod-audio/bolliedelayxt.lv2 (MOD's fork of MrBollie/bolliedelayxt.lv2)

## 2026-12-23 — João (Plugin Manager), MacBook: main-store preparation (branch joao/main-store, from upstream develop 49c4885)

- `b980808` TTL: 8 port groups (Tempo, Delay, Mix, Modulation, high/low cut on the delay input, high/low cut in the
  feedback loop; 27 controls, bypass and the tempo display left out), `modgui:discussionURL <https://forum.mod.audio/t/bollie-delay-xt-getting-out-of-beta/9208>`
  (forum thread from João), `lv2:microVersion` 1 -> 2 (0.1 -> 0.2).
- `5fd4c1c` modgui: the on/off switch showed lever down while the plugin was on (Rom, forum t/9208 #4); its two frames
  swapped. Checked in MOD UI on the Dwarf: active = top frame (lever up), bypassed = bottom frame.
- HTML manual DRAFT `docs/bolliedelayxt/` (manual.md, manual.json, build_manual.py, panel picture captured from MOD UI
  on the Dwarf), built with Paulo Moura Silva's builder (SrMouraSilva/plugins-lv2 212147e, tools/manual) into
  `docs/bolliedelayxt/0.2/manual.html` and `modgui/manual.html`; `modgui:documentation <modgui/manual.html>`.
  "To check" boxes and the DRAFT marks must go before it ships (rule 2026-12-09).
- Local build (moddwarf-new, working tree, scratch recipe ~/mod-workdir-logs/bolliexmt-local) tested on a MOD Dwarf
  v1.14.0.3373, 128 frames: loads as 0.2, 8 groups, manual served identical to the build, discussionURL reaches MOD UI,
  ping pong, modulation + phase, 4 filters, divisions 1/2..1/32., user tempo 20 and 1000, feedback/crossfeed 99,
  trails + bypass, bypass toggles: no xrun while running (DSP 15-20%); 1 xrun while adding the plugin in one of two
  runs. GUI: no broken images. Logs: ~/mod-workdir-logs/test-bollie-dwarf-{b980808,final}.txt
- No factory presets yet. Not pushed: no write access to mod-audio/bolliedelayxt.lv2 (exists since 2026-11-27, only
  master; push 403).
- `77806af` modgui: new screenshot (649x499) and thumbnail (83x64), captured from MOD UI on the Duo X (plugin alone,
  transparent background, jacks hidden), replacing the 2017 ones (old values, lever-down switch). João: replace it.
- MOD Duo X v1.14.0.3373, 128 frames, local modduox-new build: same test as the Dwarf at `bf49932` and again at `77806af`:
  0 xruns in all steps (DSP 7-9.5%), manual and both images served identical to the build, 8 groups, no broken images.
  Logs: ~/mod-workdir-logs/test-bollie-duox-{bf49932,77806af}.txt. Factory presets: João, later.
- MOD Duo v1.14.0.3364, 128 frames, local modduo-new build at `77806af` (not installed there before): loads as 0.2,
  8 groups, manual, screenshot and thumbnail served identical to the build, forum link, no broken images. Same test
  steps: 4 xruns once, in the step that switched all 4 filters on together (DSP avg 21%); none in the other steps.
  Not reproduced: 11 more switch-ons (each filter alone, then all 4 together 3 times, left running): 0 new xruns,
  DSP 16-23%. Cause unknown. Log: ~/mod-workdir-logs/test-bollie-duo-77806af.txt
- Later the same day: write access to `mod-audio/bolliedelayxt.lv2` works (`push: true`). Bollie's `develop` pushed to
  the fork unchanged (`49c4885`, the store's pin; compare: identical), and `joao/main-store` pushed (`f0883c8`).

## 2026-12-28 — João (MacBook) — manual draft reviewed by João
- `docs/bolliedelayxt/`: controls section as in the TimeWarp manual (`make_controls.py`), two drawn animations
  (`make_animations.py`: ping pong, filters), label "HCF on (FB)" corrected, "guitar" replaced by "instrument". João:
  content OK. Five "To check" boxes left (units, listening).
- From the code, not tested: Ping Pong on, then off while running, leaves Feedback at 0 until its knob moves (`run()`
  sets `tgt_fb = 0` and does not reset `cur_cp_fb`).
- Not committed: João commits manuals only with the release. Not online.

## 2026-12-30 — João (MacBook) — presets, Feedback fix and manual checks
- João on the Dwarf: 8 presets OK, quick start, pitch sweep, Trails and tap tempo OK. Tap tempo = the pedalboard's BPM
  (Transport window) on a footswitch, not a control of the plugin; transport may be stopped. Manual corrected, presets
  added to the recipes, all review boxes and draft marks removed. Manual not committed yet.
- João approved the one-line Feedback fix (Ping Pong left Feedback at 0) for the release and the courtesy PR.
- Version 0.2 → 1.0 for the main store (João): only the version numbers and the manual's address change, no code. Final
  unit tests (0 xruns on Dwarf, Duo X, Duo) were done with the same code numbered 0.2.
