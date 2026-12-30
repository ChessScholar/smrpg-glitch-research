SEED=101; load(rd(R_..'st.lua'))(); for _,t in ipairs{1,3,4} do copy(t,2) end; wr(IO..'setup1.bin',sram(0,0x2000)); savestate.save(IO..'setup1.State'); P('cursor',cursor())
