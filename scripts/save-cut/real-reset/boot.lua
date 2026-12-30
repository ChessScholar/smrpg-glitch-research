-- reset, then only buttons: Start through the title, slot 1, into the field
function playon(tag) for i=1,16 do fa(70); if i>=8 and i<=9 or i==10 or i==11 then press('Start',2,1) end; if i==10 and tag then shot(tag..'_sel') end end end
