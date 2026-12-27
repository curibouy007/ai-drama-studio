// Day 17: Byte is away. Screen lines show the empty room and the panel, no Byte.
const AWAY=n=>(t,u,q)=>{look(0,3.6,11.2-.5*q,0,3.9,1.4,38);const sc=EP.lines[n].screen;if(sc)G.panel=panel(sc,ST[n]+.08)};
const CUSTOM={1:AWAY(1),3:AWAY(3),5:AWAY(5),7:AWAY(7)};
