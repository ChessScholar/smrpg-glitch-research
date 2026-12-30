load(rd(R_..'cj.lua'))()
function cam(q) local s='' for a=0x3D8,0x3E7 do s=s..string.format('%02X',memory.read_u8(q*0x800+a,D)) end; if s:sub(1,16)==s:sub(1,4):rep(4) and s:sub(17,32)==s:sub(17,20):rep(4) then return s:sub(1,4)..' '..s:sub(17,20) end return s end
-- Left to the wall, then right under the block (loose timing), then Up + B with Up held to black
function wallJump() hold('Left',math.random(70,130)); fa(math.random(0,30)); hold('Right',math.random(20,60)); fa(math.random(0,30)); for t=1,3 do hold('Up',math.random(3,20)); hold('Up B',math.random(6,12)); for i=1,60 do hold('Up',1); if mode()==0xC3 then return true end end end return false end
function savehere(q) fa(170); local s=memory.read_u8(0x7FE,D); nav(s+1,q); press('A',2,45); press('Up',2,20); press('A',2,150); return cam(q-1) end
-- the recipe by eye: Left until he stops, Down along the edge until he is below the block, Up until he stops, jump with Up held to black
function X() return memory.read_u16_le(0x2000,D)/16 end
function wallSave(q,off) hold('Up Left',math.random(70,140)); fa(math.random(0,20)); hold('Left',math.random(25,70)); fa(math.random(0,40)); local x1=X(); local stop=48+(off or math.random(-4,4)); for i=1,60 do hold('Down',1); if X()>=stop then break end end; fa(math.random(0,40)); local a=pos(); hold('Up',math.random(20,60)); for t=1,3 do hold('Up B',math.random(6,12)); for i=1,60 do hold('Up',1); if mode()==0xC3 then return savehere(q),string.format('wall %.0f, stopped at %s',x1,a) end end end return 'no menu',a..' '..pos() end
-- final recipe: Up-Left until he stops, Left until he stops, Right until he stops (beside the block), then B while leaning Right. Camera does not move in that jump
function sideJump() hold('Up Left',math.random(75,120)); fa(math.random(0,20)); hold('Left',math.random(30,60)); fa(math.random(0,20)); hold('Right',math.random(40,70)); fa(math.random(0,30)); local a=pos()
 for t=1,4 do local d,n=math.random(2,6),math.random(6,11); for i=1,95 do local r=i>d and i<=d+n; hold((r and 'Right ' or '')..(i<=10 and 'B' or ''),1); if mode()==0xC3 then return true,a,t end end; hold('Up Left',90); hold('Left',50); hold('Right',60) end return false,a end
function lv() local s='' for i=0x7010,0x701B do s=s..string.format('%02X ',memory.read_u8(0x3000+i-0x7000,D)) end return s end
