BB84 Braket Demo Bundle (Windows)

Files
- run_bb84_menu.bat
  Menu launcher:
    1) Two-window demo (alice.py + bob.py)
    2) Full pipeline (run_bb84_full.py)
    3) Clean channel outputs
    4) Eve demo (run_bb84_eve_demo.py)

- run_bb84_eve_demo.py
  Intercept-resend (Eve) simulation; reports QBER with/without Eve.

- BB84_QKD_Demo_Presentation.pptx
  Research/demo slides.

- BB84_QKD_Report.docx
  Report / thesis-section style writeup.

How to use
1) Copy run_bb84_menu.bat and run_bb84_eve_demo.py into your project folder (same level as venv\ and alice.py).
2) Double-click run_bb84_menu.bat
3) Choose an option.

Notes
- The Eve demo default BIT_FLIP_PROBABILITY is 0.0 so the intercept-resend effect is clear (~25% QBER).
  Increase ROUNDS for a smoother estimate.
