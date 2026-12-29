#!/usr/bin/env python3
from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
if sys.flags.optimize: raise SystemExit('Run without -O')
checks=[
('discovery/A1_connectivity_check.py',[]),
('discovery/A3_assembly_check.py',[]),
('discovery/A4_theta_check.py',[]),
('final_extension/A1/check_fragmentation.py',[]),
('final_extension/A1/check_theta_round2.py',[]),
('final_extension/A2/certify_upper_s2.py',[]),
('final_extension/A3/check_directed_constants.py',[]),
('final_extension/A3/strong_regular_count.py',[]),
('final_extension/A3/regular_labelled_reference.py',[]),
('final_extension/A3/check_A5_spectrum.py',[]),
('final_extension/A4/phase_threshold.py',[]),
('final_extension/A6/check_n12.py',[]),
('final_extension/A6/check_upper_enclosures.py',[])]
for f,args in checks:
    print('RUN',f,flush=True)
    subprocess.run([sys.executable,'-B',str(root/f),*args],cwd=root,check=True)
print(f'PASS {len(checks)}/{len(checks)} structural verification scripts; exact small tests and stored count reuse.')
