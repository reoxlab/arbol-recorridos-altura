import inspect
import math
import subprocess
import wave
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from .arbol import listas, recorrer, altura, raiz

oro, vino, blanco = "#CCA757", "#80001E", "#FFF9EF"
nombres = tuple(listas)
pos = dict(A=(510,590), B=(290,835), C=(730,835), D=(150,1080), E=(430,1080), F=(870,1080))
logo = Image.open("assets/logo-v2.png").convert("RGB")
codigo = inspect.getsource(recorrer).split('if orden == "Inorden":')[1].splitlines()[1:4]
archivo = "video/arbol-recorridos-altura-9x16-v100.mp4"
y, x = np.ogrid[:1920,:1080]
luz = np.exp(-((x-500)**2+(y-840)**2)/340000)
fondo = Image.fromarray(np.uint8([19,19,21]+luz[:,:,None]*[38,6,12]))
for i in range(0,1080,45):
    for j in range(240,1920,45):
        ImageDraw.Draw(fondo).ellipse((i,j,i+2,j+2), "#523840")


@lru_cache(None)
def fuente(tam, peso):
    """Devuelve Montserrat de tamaño tam en píxeles y peso variable peso."""
    f = ImageFont.truetype(str(Path.home()/".fonts/Montserrat-Variable.ttf"),tam)
    f.set_variation_by_axes([peso])
    return f


def sello(im, centro, lado):
    """Pega en im el logo circular en centro con diámetro lado en píxeles. Devuelve nada."""
    mascara = Image.new("L",(lado,lado))
    ImageDraw.Draw(mascara).ellipse((0,0,lado-1,lado-1),255)
    im.paste(logo.resize(mascara.size),tuple(v-lado//2 for v in centro),mascara)


@lru_cache(2)
def plano(etapa, cantidad):
    """Devuelve la imagen sin cursor para etapa y cantidad de visitas o niveles visibles."""
    im = Image.new("RGB",fondo.size,vino) if etapa==8 else fondo.copy()
    d = ImageDraw.Draw(im)

    def texto(x,y,s,tam,color=blanco,peso=700,ancla="mm"):
        """Dibuja s en x,y con tamaño, color, peso y ancla dados. Sin retorno. Ajusta el ancho."""
        while d.textlength(s,font=fuente(tam,peso))>936:
            tam-=1
        d.text((x,y),s,color,fuente(tam,peso),anchor=ancla)

    sello(im,(380,72),104)
    texto(600,72,"REOX LAB",50,oro,800)
    d.rounded_rectangle((300,136,780,201),32,"#411A25",oro,2)
    texto(540,168,"Simulado con Python",36)
    if etapa==8:
        sello(im,(540,677),420)
        texto(540,1020,"¡Suscríbete!",112,oro,800)
        texto(540,1170,"Ciencia y tecnología sin humo",54)
        texto(540,1320,"@reoxlab",68,oro)
        return im
    orden = nombres[{0:0,1:0,2:1,3:1,4:2}.get(etapa,0)]
    seq = listas[orden]
    titulo = [f"¿Los mismos {len(seq)} nodos, tres listas distintas?",orden,orden,"Inorden en Python","Postorden",
              f"{len(set(seq))} nodos",f"{len(set(listas.values()))} listas distintas",f"Altura de {altura(raiz)} niveles"][etapa]
    texto(540,316,titulo,87,blanco,800)
    subt = ["Piensa recursivo","Raíz · Izquierda · Derecha","Izquierda · Raíz · Derecha",
            "Izquierda · Raíz · Derecha","Izquierda · Derecha · Raíz","Cada nodo se visita una vez",
            "Cambia el turno de la raíz","De la raíz a la hoja más lejana"][etapa]
    texto(540,427,subt,44,oro,600)
    vistos = seq[:cantidad] if etapa<5 else ("ABD"[:cantidad] if etapa==7 else seq)
    for a,b in ("AB","AC","BD","BE","CF"):
        d.line((pos[a],pos[b]),oro if a in vistos and b in vistos else "#81626A",10)
    for letra,(cx,cy) in pos.items():
        activo = letra in vistos
        actual = activo and letra==vistos[-1] and etapa!=5 and etapa!=6
        for r,c in [(83,"#743346" if actual else "#311E26"),(73,oro if activo else "#997980"),(68,oro if actual else vino if activo else "#221C23")]:
            d.ellipse((cx-r,cy-r,cx+r,cy+r),c)
        texto(cx,cy-3,letra,76,"#20161B" if actual else blanco)
    if etapa==3:
        d.rounded_rectangle((82,1220,946,1570),35,"#19191C",oro,3)
        for i,linea in enumerate(codigo):
            texto(135,1290+i*102,linea.strip(),54,oro if i==1 else blanco,600,"lm")
    elif etapa==7:
        texto(510,1280,"Un camino de altura máxima",46,oro)
        texto(510,1430,"  ·  ".join(vistos),90)
    elif etapa<3:
        texto(510,1280,"Orden de visita",45,oro)
        for i,k in enumerate(seq):
            cx=150+i*144
            d.rounded_rectangle((cx-61,1370,cx+61,1510),24,"#361F28",oro if i<cantidad else "#62434A",3)
            if i<cantidad:
                texto(cx,1435,k,70,oro if i==cantidad-1 else blanco)
    else:
        for i,(nombre,fila) in enumerate(listas.items()):
            cy=1250+i*126
            d.rounded_rectangle((72,cy-54,946,cy+54),22,vino if i==2 else "#292226")
            texto(98,cy,nombre,42,blanco,650,"lm")
            for j,k in enumerate(fila):
                cx=458+j*81
                if k=="A":
                    d.rounded_rectangle((cx-33,cy-40,cx+33,cy+40),14,oro)
                texto(cx,cy-2,k,52,"#21171B" if k=="A" else blanco)
                if etapa==4 and i==2 and j==cantidad-1:
                    d.line((cx-24,cy+44,cx+24,cy+44),blanco,5)
    return im


def cuadro(n):
    """Devuelve el fotograma n a 30 fps. El cursor sigue las aristas entre visitas."""
    t=n/30
    cortes=(0,3,10,20,24,36,37.5,39,42,45)
    e=sum(t>=c for c in cortes)-1
    if e in (5,6,8):
        return plano(e,6)
    ruta=(listas["Preorden"],listas["Preorden"],listas["Inorden"],listas["Inorden"],listas["Postorden"],"","","ABD")[e]
    u=(t-cortes[e])/(cortes[e+1]-cortes[e])*len(ruta)
    i=int(u)
    f=u-i
    im=plano(e,i+1).copy()
    caminos={"DE":"DBE","EC":"EBAC","EA":"EBA","BF":"BACF","CF":"CF"}
    a,b=ruta[i],ruta[min(i+1,len(ruta)-1)]
    camino=caminos.get(a+b,a+b)
    v=max(0,(f-.42)/.58)*(len(camino)-1)
    j=int(v)
    p,q=(pos[k] for k in camino[j:j+2])
    ang=math.pi*(1.5+.28*math.sin(2*math.pi*f/(1 if a==b else .42)))
    cx,cy=[round(h+(k-h)*(v-j)) for h,k in zip(p,q)]
    if f<=.42 or a==b:
        cx+=round(76*math.cos(ang))
        cy+=round(76*math.sin(ang))
    else:
        cy-=76
    d=ImageDraw.Draw(im)
    for r,c in [(27,"#63391C"),(21,"#FFBF39"),(13,"#FFFFED")]:
        d.ellipse((cx-r,cy-r,cx+r,cy+r),c)
    return im


def musica(ruta):
    """Escribe en ruta una composición propia CC0 1.0 en PCM mono, sin retorno. Tiempos en segundos."""
    sr=48000
    mezcla=np.zeros(45*sr)
    for i in range(144):
        inicio=i*sr*5//16
        acorde=[(50,57,65,69,76),(46,53,62,65,72),(53,60,64,69,72),(48,55,64,67,74)][i//8%4]
        for voz in range(3):
            t=np.arange(min(len(mezcla)-inicio,2*sr))/sr
            nota=acorde[(0,1,[2,4,3,1,3,4,2,3][i%8])[voz]]
            fase=2*np.pi*440*2**((nota-69)/12)*t
            if voz==0 and i%4==0:
                mezcla[inicio:inicio+len(t)]+=.55*np.sin(fase/2)*np.exp(-2*t)+.4*np.sin(320*t-7*np.exp(-35*t))*np.exp(-14*t)
            if voz==1 and i%2==0 or voz==2:
                mezcla[inicio:inicio+len(t)]+=(.22 if voz==1 else .26)*np.exp(-4*t)*(1-np.exp(-90*t))*(np.sin(fase)+.25*np.sin(2.002*fase))
    mezcla[-sr:]*=np.linspace(1,0,sr)
    mezcla*=min(.1/np.sqrt(np.mean(mezcla**2)),.94/max(abs(mezcla)))
    with wave.open(ruta,"wb") as w:
        w.setparams((1,2,sr,0,"NONE","NONE"))
        w.writeframes((mezcla*32767).astype("<i2").tobytes())


if __name__=="__main__":
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        wav=tmp+"/tema.wav"
        musica(wav)
        with subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","30","-i","-","-i",wav,"-c:v","libx264","-preset","veryfast","-crf","16","-pix_fmt","yuv420p","-c:a","aac","-b:a","160k","-movflags","+faststart",archivo],stdin=subprocess.PIPE) as proc:
            for n in range(1350):
                proc.stdin.write(cuadro(n).tobytes())
            proc.stdin.close()
            assert proc.wait()==0
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss","30","-i",archivo,"-frames:v","1","video/arbol-recorridos-altura-portada.png"],check=True)
