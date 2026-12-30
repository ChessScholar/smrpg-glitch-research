-- control: same jump and same A press, but the save is allowed to finish; then power on, load it, same route
savestate.load(IO..'b_a1.State'); hold('A',1); fa(60); P('normal save, sum ok',sumokS(1),'byte 455',string.format('%02X',memory.read_u8(0x455,D))); JS({Power=true}); FA()
local f0=emu.framecount(); local n=0; while room()~=16 and n<1500 do hold('Start',2); fa(4); n=n+6 end; fa(150); P('loaded',st())
run(190,300,60); run(246,347,60); run(304,377,60); run(338,394,60); for i=1,60 do if mode()==0xC3 then break end; hold('Down Right Y',1) end; fa(100); P('map spot',spot())
mv('Up'); P('spot',spot()); mv('A'); P('spot',spot()); n=0; while room()~=439 and n<900 do hold('A',2); fa(6); n=n+8 end; P('keep',st())
n=0; while not (mode()==0xC3 and room()==15) and n<2500 do hold('A',2); fa(3); n=n+5 end; fa(150); shot('H1'); P('map after the scene, spot',spot(),n); savestate.save(IO..'ctl_map.State')
for _,d in ipairs{'Up','Left','Right','Down'} do savestate.load(IO..'ctl_map.State'); P(d,mv(d)) end
savestate.load(IO..'ctl_map.State'); mv('Up'); mv('Up'); P('Up Up',spot()); shot('H2')
