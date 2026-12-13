import numpy as np, wave
SR=44100; D=15.0; t=np.arange(int(SR*D))/SR
def note(m): return 440*2**((m-69)/12)
out=np.zeros_like(t)
chords=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]]  # C Am F G
seg=D/4
for i,ch in enumerate(chords):
    s=int(i*seg*SR); e=int(min(D,(i+1)*seg+0.6)*SR); tt=t[s:e]-i*seg
    env=np.minimum(1,tt/0.8)*np.exp(-np.maximum(0,tt-seg)*3)
    for m in ch:
        f=note(m-12)
        out[s:e]+=0.05*env*(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt+0.3)+0.15*np.sin(2*np.pi*f*1.003*tt))
# campanitas: arpegio en corcheas
beat=60/96/2; k=0
while k*beat<D-0.5:
    ci=min(3,int(k*beat/seg)); ch=chords[ci]; m=ch[[0,1,2,3,2,1][k%6]]+12
    s=int(k*beat*SR); L=int(1.2*SR); tt=np.arange(min(L,len(t)-s))/SR
    out[s:s+len(tt)]+=0.035*np.exp(-tt*4)*(np.sin(2*np.pi*note(m)*tt)+0.4*np.sin(2*np.pi*note(m)*3*tt)*np.exp(-tt*8))
    k+=1
fade=np.minimum(1,t/0.5)*np.minimum(1,(D-t)/1.5); out*=fade
out=out/np.max(np.abs(out))*0.5
st=np.stack([out,np.roll(out,int(0.012*SR))],1)
w=wave.open('musica.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
print('ok')
