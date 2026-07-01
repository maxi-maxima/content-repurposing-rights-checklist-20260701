import pathlib, subprocess, sys
root=pathlib.Path(__file__).resolve().parents[1]
r=subprocess.run([sys.executable, str(root/'src'/'content_repurposing_rights_checklist_20260701.py'), str(root/'examples'/'assets.csv')], text=True, capture_output=True)
assert r.returncode==0, r.stdout+r.stderr
assert 'issues=0' in r.stdout
print('self_check OK')
