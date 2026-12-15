# SPEC — Recorridos y altura de un árbol v1.0.0

## Contexto

Vídeo Reox Lab de la serie «Piensa recursivo» (5 artículos en
reoxlab.com, 2 por semana): cubre 2 problemas de la Familia 4
(Árboles y grafos): los recorridos (preorden, inorden, postorden)
y la altura. El artículo F4 (Árboles y grafos) sale el mié 31 mar
2027 19:30, tras publicar este vídeo y `flood-fill-dfs` (31 mar
19:00).

Referencia interna (SOLO en SPEC/README internos, NUNCA en el vídeo
ni en el texto de publicación): serie «Piensa recursivo», plan
`~/workspace/reoxlab/plan-videos-recursividad.md` (§4, V10). Sin
reel original: recorridos y altura son problemas clásicos de
recursividad; no hay autor a acreditar ni enlace al original.

Repo: Gitea privado `fpena/arbol-recorridos-altura` + GitHub
público `reoxlab/arbol-recorridos-altura`, rama `dev`. **SIN CREAR
todavía: los repos se crean cuando llegue el turno de este vídeo
en la cola; cada repo nuevo necesita el sí expreso de Francisco
DESPUÉS de su aviso de control de riesgo (la aprobación general
de la serie NO sustituye esos síes por repo).**
**Publicación: martes 30 de marzo de 2027, 19:00 CST, en las
5 redes** (Facebook, Instagram, Threads, YouTube, X).

## Cifras medidas (re-medir en el repo, no imponer)

El equipo RE-MIDE cada cifra dentro de su propio repo antes de
verificar el render. Las cifras de abajo son la referencia de la
corrida de Magi del 8 dic 2026 (`mediciones-recursividad-ext.py`);
el vídeo publica las de su propia corrida de verificación.

- ÁRBOL FIJO de 6 nodos A–F: A raíz; B con hijos D y E; C con
  hijo F. Fijar este árbol en el SPEC y en el repo para que las
  tres listas sean las medidas.
- Preorden: A B D E C F. Inorden: D B E A C F. Postorden:
  D E B F C A. Altura: 3 niveles.
- Los tres recorridos visitan los 6 nodos, en distinto orden.
- NO usar el árbol de Pitágoras (fractal) como si fuera este
  árbol: es apoyo visual, no el objeto. El objeto es el árbol
  de 6 nodos fijado aquí.

## Entrega

- Vídeo: `arbol-recorridos-altura-9x16-v100.mp4`, **45,0 s
  exactos**, 1080×1920, 30 fps, h264, **con pista de audio real**
  (música propia CC0 1.0, sin voz genérica, sin narración).
- Español en pantalla, valores adimensionales,
  **una cifra por plano**. Coma decimal siempre.
- Sin leyenda de crédito al autor original en el vídeo (no hay
  autor: problemas clásicos).
- Toda función lleva comentario/docstring en español (qué hace,
  parámetros, qué devuelve, lo no obvio).
- Tests en verde (pytest del proyecto).
- Commit en `dev` + push a `origin/dev`. Informe con HEAD, tests,
  md5 del vídeo y números medidos.

## Esqueleto maestro (45 s, guía de marca §2.3)

Capas fijas: logo v2 (gráfico, no solo texto) en cabecera desde el
fotograma 0 junto a `REOX LAB`; pastilla «Simulado con Python»
bajo la cabecera (y ≈ 130–200, NUNCA en la franja inferior);
simulación a cuadro completo 9:16; música propia CC0; zonas seguras
libres. Paleta: vino `#80001E`, dorado `#CCA757`, carbón `#131315`;
Montserrat (DejaVu Sans solo para glifos matemáticos).

1. **0–3 s — Gancho:** el árbol dibujado con el punto ya
   recorriéndolo desde el fotograma 0, con la pregunta en grande
   encima (1 línea): «¿Los mismos 6 nodos, tres listas
   distintas?». Cero código.
2. **3–10 s — Referencia:** preorden (A B D E C F): el punto
   visita raíz, izquierda, derecha; se señala el orden. Una
   cifra por plano.
3. **10–20 s — Cambio:** inorden (D B E A C F): el mismo árbol,
   el punto lo recorre de otra forma; mismo encuadre.
4. **20–24 s — Núcleo técnico:** sobre la simulación, fragmento
   FIJO de 1–6 líneas clave del código real, letra grande, sin
   recortar. Usar líneas reales del código (p. ej. la visita
   recursiva `visitar(nodo.izq); lista.append(nodo); visitar(nodo.der)`).
   El archivo completo queda en el repo y enlazado en la
   descripción.
5. **24–36 s — Contraste:** postorden (D E B F C A) frente a
   preorden e inorden, misma escala: los 6 nodos en los tres
   casos, en distinto orden; se señala dónde cambia cada lista.
6. **36–42 s — Veredicto:** se responde la pregunta inicial con
   los números MEDIDOS: 6 nodos, 3 listas distintas, altura 3
   niveles (el camino más largo a una hoja). El orden de visita
   es la idea.
7. **42–45 s — Tarjeta final (3 s, diseño único):** fondo vino
   `#80001E`, «¡Suscríbete!» en dorado, lema «Ciencia y tecnología
   sin humo» en blanco, `@reoxlab` en dorado. Solo al final.

## Límites y honestidad

- El árbol es el de 6 nodos fijado en este SPEC (A raíz; B con
  D,E; C con F). No sustituirlo por el árbol de Pitágoras ni por
  otro árbol: las tres listas medidas dependen de él.
- La altura (3 niveles) se mide como el camino más largo a una
  hoja.

## Render

- Estructura sugerida: `src/arbol/` con el cálculo (`arbol.py`:
  árbol fijo de 6 nodos + recorridos recursivos pre/in/postorden
  + altura) y el render (pygame 2D: el árbol dibujado, un punto
  que lo recorre tres veces y la lista de visitados que se
  escribe distinta cada vez; la simulación llena el cuadro
  9:16). Música: sintetizar pista propia CC0 1.0 o reutilizar
  `soundtrack()` de `pong-ia/render.py`.
- Modelo de construcción: todo en Skynet (agy en Skynet construye y
  renderiza directo; el piloto a Magi se abandonó el 8 dic 2026).
- Añadir/actualizar tests: preorden A B D E C F, inorden
  D B E A C F, postorden D E B F C A; altura 3; los tres
  recorridos visitan 6 nodos; duración 45,0 s; 1080×1920; 30 fps;
  pista de audio presente; primer fotograma con el punto
  recorriendo; tarjeta final solo en los últimos 3 s; sin texto
  «Inspirado en» en ningún fotograma.

## Verificación antes de entregar

- `ffprobe`: 1080×1920, 30 fps, 45,0 s, pista de audio presente.
- Fotogramas leídos: t≈0 (gancho en movimiento), t≈6
  (referencia, preorden), t≈22 (núcleo técnico), t≈30
  (contraste de los tres recorridos), t≈39 (veredicto), t≈43,5
  (tarjeta).
- `md5sum` del vídeo anotado en el informe.
- `git log --oneline -3` y `git status` limpio tras el push;
  HEAD = origin/dev.
- Crons (SOLO tras verificar, los crea el agente principal):
  IG/Threads el 30 mar 19:00; FB/YT programar el 2 mar 19:00;
  X programar el 2 mar 19:15.
