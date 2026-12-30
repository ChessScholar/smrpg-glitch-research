"""Settings used by the Snes9x tests: where your game, your emulator core and your save files are.
setup_workspace.py writes your work folder into the line starting with G. The environment variables win over it."""
import os
G = os.environ.get('SMRPG_WORK') or r'C:\SMRPG'
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))                  # folder of this test
CORE = os.environ.get('SNES9X_CORE') or os.path.join(G, 'snes9x_libretro.dll')     # Linux: snes9x_libretro.so
ROMS = {'JP': os.environ.get('SMRPG_JP') or os.path.join(G, 'jp.sfc'), 'US': os.environ.get('SMRPG_US') or os.path.join(G, 'us.sfc')}
SAVES = os.path.join(G, 'saves')                                                    # save files (.srm)
STATES = os.path.join(G, 'smrpg-glitch-fuzzer', 'states')                          # made by smrpg-glitch-fuzzer/scripts/mkstates.py
OUT = SYS = os.path.join(BASE, 'out'); os.makedirs(OUT, exist_ok=True)
