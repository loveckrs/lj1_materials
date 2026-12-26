import hashlib, struct, os, json, collections
SRC="/home/hatch/workspace/pc-client/extracted/lj1_182client"
OUT="/home/hatch/workspace/proactivity/fire-dragon-20261225/light-assets"
# --- standard DES (decrypt, ECB, 8-byte blocks) ---
IP=[58,50,42,34,26,18,10,2,60,52,44,36,28,20,12,4,62,54,46,38,30,22,14,6,64,56,48,40,32,24,16,8,57,49,41,33,25,17,9,1,59,51,43,35,27,19,11,3,61,53,45,37,29,21,13,5,63,55,47,39,31,23,15,7]
FP=[40,8,48,16,56,24,64,32,39,7,47,15,55,23,63,31,38,6,46,14,54,22,62,30,37,5,45,13,53,21,61,29,36,4,44,12,52,20,60,28,35,3,43,11,51,19,59,27,34,2,42,10,50,18,58,26,33,1,41,9,49,17,57,25]
E=[32,1,2,3,4,5,4,5,6,7,8,9,8,9,10,11,12,13,12,13,14,15,16,17,16,17,18,19,20,21,20,21,22,23,24,25,24,25,26,27,28,29,28,29,30,31,32,1]
P=[16,7,20,21,29,12,28,17,1,15,23,26,5,18,31,10,2,8,24,14,32,27,3,9,19,13,30,6,22,11,4,25]
PC1=[57,49,41,33,25,17,9,1,58,50,42,34,26,18,10,2,59,51,43,35,27,19,11,3,60,52,44,36,63,55,47,39,31,23,15,7,62,54,46,38,30,22,14,6,61,53,45,37,29,21,13,5,28,20,12,4]
PC2=[14,17,11,24,1,5,3,28,15,6,21,10,23,19,12,4,26,8,16,7,27,20,13,2,41,52,31,37,47,55,30,40,51,45,33,48,44,49,39,56,34,53,46,42,50,36,29,32]
SH=[1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]
S=[[[14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],[0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],[4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],[15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13]],
[[15,1,8,14,6,11,3,4,9,7,12,10,5,0,15,8] if False else [15,1,8,14,6,11,3,4,9,7,12,10,5,0,15,8],[3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],[0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],[13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9]],
[[10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],[13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],[13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],[1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12]],
[[7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],[13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],[10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],[3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14]],
[[2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],[14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],[4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],[11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3]],
[[12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],[10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],[9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],[4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13]],
[[4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],[13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],[1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],[6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12]],
[[13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],[1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],[7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],[2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11]]]
# fix S2 first row (standard): 15,1,8,14,6,11,3,4,9,7,12,10,5,0,15,8 is wrong at idx14 -> 3
def perm(x,tbl,n):
    y=0
    for p in tbl: y=(y<<1)|((x>>(n-p))&1)
    return y
_cb=open(os.path.join(SRC,"common.bin"),'rb').read()
def _va(a,n): return list(_cb[a-0x400000:a-0x400000+n])
IP=_va(0x486da0,64); FP=_va(0x486de0,64); PC1=_va(0x486e20,56); PC2=_va(0x486e68,48); P=_va(0x487098,32)
_s=_va(0x486e98,512); S=[[_s[i*64+r*16:i*64+(r+1)*16] for r in range(4)] for i in range(8)]
KEY=b"~!@#%^$<"  # common.bin VA 0x48add8, init 0x413e30 XOR-fold into 8 bytes
k=perm(int.from_bytes(KEY,'big'),PC1,64); C,D=k>>28,k&0x0fffffff; sub=[]
for s in SH:
    C=((C<<s)|(C>>(28-s)))&0x0fffffff; D=((D<<s)|(D>>(28-s)))&0x0fffffff
    sub.append(perm((C<<28)|D,PC2,56))
def des_dec_block(b):
    x=perm(int.from_bytes(b,'big'),IP,64); L,R=x>>32,x&0xffffffff
    for sk in reversed(sub):
        f=perm(R,E,32)^sk; out=0
        for i in range(8):
            v=(f>>(42-6*i))&0x3f; row=((v&0x20)>>4)|(v&1); col=(v>>1)&0xf
            out=(out<<4)|S[i][row][col]
        L,R=R,L^perm(out,P,32)
    return perm((R<<32)|L,FP,64).to_bytes(8,'big')
def des_dec(data):
    n=len(data)&~7
    return b''.join(des_dec_block(data[i:i+8]) for i in range(0,n,8))+data[n:]
# --- Text.idx ---
idx=open(os.path.join(SRC,"Text.idx"),'rb').read()
count=struct.unpack('<I',idx[:4])[0]
dec=des_dec(idx[4:])  # client: 0x413e20(buf=idx+4,len=filesize-4) truncates to multiple of 8
entries=[]
for i in range(count):
    e=dec[i*28:(i+1)*28]
    off=struct.unpack('<I',e[:4])[0]; name=e[4:24].split(b'\0')[0].decode('ascii','replace')
    size=struct.unpack('<I',e[24:28])[0]; entries.append((name,off,size))
print("idx count",count,"first",entries[:5],"last",entries[-3:])
names=[e[0] for e in entries]
print("names printable frac",sum(1 for n in names if n and all(32<=ord(c)<127 for c in n))/len(names))
print("sorted case-insens",names==sorted(names,key=str.lower))
hit=[e for e in entries if e[0].lower()=="source.lmp"]
print("source.lmp in Text.pak",hit)
# client pak objects 0x419870: Text=encrypted(0x4193e0), Sprite/Tile=plain(0x419240);
# source.lmp loader 0x438362 uses clone of Sprite object (0x4a2310) -> Sprite.pak, raw
sidx=open(os.path.join(SRC,"Sprite.idx"),'rb').read()
scnt=struct.unpack('<I',sidx[:4])[0]; sent=[]
for i in range(scnt):
    e=sidx[4+i*28:4+(i+1)*28]
    sent.append((e[4:24].split(b'\0')[0].decode(),struct.unpack('<I',e[:4])[0],struct.unpack('<I',e[24:28])[0]))
shit=[e for e in sent if e[0].lower()=="source.lmp"]; print("Sprite.idx source",shit,"count",scnt)
name,off,size=shit[0]
with open(os.path.join(SRC,"Sprite.pak"),'rb') as f:
    f.seek(off); lmp=f.read(size)
open(os.path.join(OUT,"source.lmp"),'wb').write(lmp)
# shade
shade=open(os.path.join(SRC,"shade.dat"),'rb').read()
open(os.path.join(OUT,"shade.dat"),'wb').write(shade)
open(os.path.join(OUT,"shade-640x420-clamp9.bin"),'wb').write(bytes(min(b,9) for b in shade[:268800]))
# --- common.bin cap + channel tables ---
cb=open(os.path.join(SRC,"common.bin"),'rb').read()
def va(va,n): return cb[va-0x400000:va-0x400000+n]
cap_out=[list(va(0x490d88+i*32,32)) for i in range(16)]
cap_in=[list(va(0x490f88+i*32,32)) for i in range(16)]
def words(addr,n): return list(struct.unpack('<%dH'%n,va(addr,2*n)))
A=words(0x4907c4,320); B=words(0x490a44,320); Cw=words(0x490cc4,96)
# 0x4562d0 phase2: pass=shade 0..9, i=channel 0..31
# B: row=B[Cw[i]+pass*32]; G: row=A[Cw[32+i]+pass*32]; R: row=B[Cw[64+i]+pass*32]
# table[shade][channel][cap] = floor(row*cap/31)  (phase1 multiply table 0x5c1d00/2500/2d00)
chan={}
for label,W1,W2 in [("B",Cw[0:32],B),("G",Cw[32:64],A),("R",Cw[64:96],B)]:
    rows=[[W2[W1[i]+p*32] for i in range(32)] for p in range(10)]
    chan[label]={"w1":W1,"effective_row_by_shade_channel":rows,
                 "table_shade_channel_cap":[[[rows[s][ch]*cap//31 for cap in range(32)] for ch in range(32)] for s in range(10)]}
meta={
 "source_client":SRC,
 "shade.dat":{"size":len(shade),"sha256":hashlib.sha256(shade).hexdigest(),
   "used_bytes":268800,"tail_unused":len(shade)-268800,
   "counter_first268800":sorted(collections.Counter(shade[:268800]).items()),
   "mean_clamp9":sum(min(b,9) for b in shade[:268800])/268800},
 "source.lmp":{"pak":"Sprite.pak (not Text.pak; Text.pak DES-decrypted 25935 entries, no source.lmp)","idx_entry":{"name":name,"pak_offset":off,"size":size},
   "sha256":hashlib.sha256(lmp).hexdigest(),"size":len(lmp)},
 "cap_outdoor_0x490d88":cap_out,"cap_indoor_0x490f88":cap_in,
 "channel_tables_0x4562d0":chan,
 "word_tables":{"A_0x4907c4":A,"B_0x490a44":B,"C_0x490cc4_96":Cw},
}
# parse lmp masks: header 16 offsets + 16 (w,h) dword pairs (loader 0x438383)
offs=list(struct.unpack('<16I',lmp[:64]))
dims=[struct.unpack('<II',lmp[64+i*8:72+i*8]) for i in range(16)]
masks=[]
for i,(o,(w,h)) in enumerate(zip(offs,dims)):
    seg=lmp[o:o+w*h]
    masks.append({"radius":i,"offset":o,"w":w,"h":h,"bytes":w*h,
      "min":min(seg) if seg else None,"max":max(seg) if seg else None,
      "center":seg[(h//2)*w+w//2] if seg else None,
      "nonzero":sum(1 for b in seg if b),
      "sha256":hashlib.sha256(seg).hexdigest()})
    print("mask",i,o,w,h,"range",masks[-1]["min"],masks[-1]["max"],"center",masks[-1]["center"],"nonzero",masks[-1]["nonzero"])
meta["source.lmp"]["header_offsets"]=offs
meta["source.lmp"]["dims_w_h"]=[list(d) for d in dims]
meta["source.lmp"]["masks"]=masks
meta["source.lmp"]["header_bytes"]=192
meta["text_pak_check"]={"entries":count,"source_lmp_present":bool(hit),
  "des":"ECB decrypt, key string at common.bin VA 0x48add8 XOR-folded to 8 bytes (init 0x413e30), tables IP/FP/PC1/PC2/S/P read from common.bin 0x486da0..0x487098, len truncated to multiple of 8 (0x413e20)"}
json.dump(meta,open(os.path.join(OUT,"light-tables.json"),'w'),ensure_ascii=False,indent=1)
for f in ["shade.dat","shade-640x420-clamp9.bin","source.lmp","light-tables.json"]:
    d=open(os.path.join(OUT,f),'rb').read(); print(f,len(d),hashlib.sha256(d).hexdigest())
print("cap_in[3]",cap_in[3]); print("chan R rows shade4",chan["R"]["effective_row_by_shade_channel"][4])
print("chan G rows shade4",chan["G"]["effective_row_by_shade_channel"][4])
print("chan B rows shade4",chan["B"]["effective_row_by_shade_channel"][4])
