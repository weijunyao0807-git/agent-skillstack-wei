# R7 final candidate comparison / 第七轮定版验收

Frozen test plan 2027-01-01. No model inference occurred during preparation; this is a runner checkpoint, not a completed benchmark or release.

- Two groups: no skill package vs fixed candidate R7 with explicitly opted-in host evidence broker. The broker is NOT wired into stock/native text-only Codex; conclusions must identify the host configuration. No pretrained model weights changed.
- Six tasks (four continuity tasks plus cross-module dependency and repeat-symbol held-out fixtures), two balanced paired repetitions per task, 24 trajectories / 48 planned user-model turns. Freeze hashes and random schedule before launching.
- Each trajectory starts a new ephemeral isolated thread; same model GPT-6.3 Astra, standard tier, low effort, dynamic read tool and task inputs. No automatic preloading; simple tasks omit skill intro. No unnecessary model runs or hidden retries.
- Same allowed fixtures; explicit reads/versions, current exact symbol evidence and behavior independently checked. No undisclosed receipt, failed delivery or confirmed compaction. No source beyond allowlist. All completed failures count.
- Input/output/cached subset, total tokens, elapsed time, tool calls, physical and repeated reads, receipts, failed turns (not actual retry counts), and complete/missing pairs reported. Use matching pairs only; no comparisons across hosts/settings or fabricated data.
- Benchmark can be run only using the actual supported authorized Codex app-server on the local desktop (R6 exact session implementation was previously tested there). Never try to bypass quota or permissions. Cloud app-server launch previously failed; no retry without evidence of a genuinely available supported service.
- The source candidate is frozen separately; do not publish or install as final until real behavior and release evidence verified. Existing MIT and upstream attributions remain intact.

## Restore and run
Restore the exact verified R6 review archive (SHA-256 42a87635558255c97df9936c41701f9433081b03290fc8be387485298a8e745c) into `r6-evidence/` and R7 static archive (SHA-256 7e36f9a141eeb8d0113e7c01b277016faf9944db7494cadfb9959440e146b814) candidate into `candidate-r7/` under the same isolated root. Reject unsafe archive paths; preserve bytes. Extract this checkpoint into the same root, not the production checkout. Do not run installer.

From `live-r7/`:
```
python -B paired.py selftest
python -B paired.py run --output final-freeze --start 0 --end 2
```
Only use explicit safe ranges after checking available quota and previous results. Resume using the next unstarted range, never overwrite or rerun partial trajectories silently. Retain a copy of the frozen protocol. For the planned 24 jobs, start=0 end=24; smaller matched blocks are preferred. If a block terminates, retain partial data and mark the missing pairs.
```
python -B analyze.py final-freeze
```
No live data means no benchmark report. Summarized differences require complete comparable arms, and behavior/evidence standard must pass before considering promotion. The native text-only skill alone has not been tested by this opt-in host configuration.
