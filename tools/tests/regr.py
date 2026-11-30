import json, sys, datetime as dt, contextlib, io
sys.path.insert(0, sys.argv[1] + "/tools")
import posting as P
s = P.load_json(P.SETTINGS)
out = {}
for d in ["2026-11-09", "2026-11-20", "2026-12-01", "2026-12-15", "2026-12-28", "2027-01-10", "2027-01-25"]:
    today = P.day(d)
    log, held = P.read_log(), P.holds(s)
    for key in ("bad-energie", "tezgel"):
        fp = P.build_plan(key, s, today, log, held, None)
        fp.pop("monatslimit", None)
        out[f"{d}|{key}"] = fp
    with contextlib.redirect_stdout(io.StringIO()):
        P.cmd_plan(s, today)
    jobs = [r for r in P.due(s, today)[0] if r["firma"] != "coday"]
    out[f"{d}|jobs"] = jobs
print(json.dumps(out, ensure_ascii=False, sort_keys=True))
