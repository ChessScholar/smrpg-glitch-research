SEED=1; load(rd(R_..'st.lua'))()
putsram(R_..'img/plain.bin'); joypad.set({Power=true}); emu.frameadvance(); putsram(R_..'img/plain.bin'); title(); P('card in, power on, cursor',cursor(),'LV',first(1),first(2)); fix(2)
loadwait(1); trade(); P(' back in room',room(),pos()); local c=cornerIn(); local ok=eyesB(3); if ok then store(1) end; P('slot 1 corner',c,'jump',ok,cam(1)); plainreset(); wr(IO..'setup1.bin',sram(0,0x2000)); savestate.save(IO..'setup1.State')
