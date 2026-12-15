import json
import subprocess

import numpy as np
import pytest
from PIL import Image, ImageDraw
from src.arbol import render as r
from src.arbol.arbol import altura, raiz, recorrer


@pytest.mark.parametrize("orden,esperado", [
    ("Preorden","ABDECF"), ("Inorden","DBEACF"), ("Postorden","DEBFCA")])
def test_orden(orden, esperado):
    """Comprueba orden y letras contra esperado, sin repetir nodos. No devuelve valor."""
    fila = recorrer(orden)
    assert fila == esperado == r.listas[orden]
    assert sorted(fila) == list("ABCDEF")


def test_altura():
    """Sin argumentos ni retorno, verifica las listas distintas y la altura por niveles."""
    assert len(set(r.listas.values())) == 3
    assert altura(None) == 0 and altura(raiz.izq.izq) == 1
    assert altura(raiz) == 3


def test_formato():
    """Lee el archivo final sin argumentos y verifica ambas pistas. No devuelve valor."""
    datos = json.loads(subprocess.check_output([
        "ffprobe","-v","error","-show_streams","-of","json",r.archivo]))
    v,a = datos["streams"]
    assert (v["width"],v["height"],v["avg_frame_rate"]) == (1080,1920,"30/1")
    assert v["codec_name"] == "h264" and v["nb_frames"] == "1350"
    assert a["codec_name"] == "aac" and float(a["duration"]) == float(v["duration"]) == 45


def test_rotulos(monkeypatch):
    """Registra textos con monkeypatch en toda la secuencia. No devuelve valor."""
    original = ImageDraw.ImageDraw.text
    textos = []
    def registrar(dibujo, punto, cadena, *args, **kwargs):
        """Guarda cadena y devuelve el resultado de dibujarla en punto con las opciones recibidas."""
        textos.append(cadena)
        return original(dibujo,punto,cadena,*args,**kwargs)
    monkeypatch.setattr(ImageDraw.ImageDraw,"text",registrar)
    r.plano.cache_clear()
    for n in range(1350):
        r.cuadro(n)
        assert ("¡Suscríbete!" in textos) == (n>=1260)
        assert (r.codigo[1].strip() in textos) == (600<=n<720)
        assert "inspirado en" not in " ".join(textos).lower()
        if n in (599,719,1259):
            textos.clear()


def test_pixeles():
    """Sin argumentos ni retorno, revisa movimiento, portada y cierre en el vídeo decodificado."""
    raw = subprocess.check_output(["ffmpeg","-v","error","-i",r.archivo,
        "-vf","select=eq(n\\,0)+eq(n\\,2)+eq(n\\,900)+eq(n\\,1259)+eq(n\\,1260)+eq(n\\,1349)",
        "-fps_mode","passthrough","-f","rawvideo","-pix_fmt","rgb24","-"])
    frames = np.frombuffer(raw,np.uint8).reshape(6,1920,1080,3)
    assert np.array_equal(frames[2],np.asarray(Image.open("video/arbol-recorridos-altura-portada.png")))
    for frame,n in zip(frames,(0,2,900,1259,1260,1349)):
        assert np.mean(abs(frame.astype(np.int16)-np.asarray(r.cuadro(n)))) < 5
    assert np.all(frames[0,514,510]>200)
    assert frames[1,514,510,2]<190
