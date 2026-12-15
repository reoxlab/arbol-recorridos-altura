# Recorridos y altura de un árbol · Propuesta para revisión

## Instagram

¿Cómo se obtienen 3 listas distintas al recorrer los mismos 6 nodos?

En preorden se anota la raíz antes de recorrer sus dos subárboles. En inorden se anota entre ambos recorridos, mientras que en postorden se deja para el final. La misma regla se aplica en cada subárbol.

En la simulación con Python se obtiene una altura de 3 niveles. Para comprobarlo, se puede seguir el camino de A a D pasando por B.

#ReoxLab #python #recursividad #arbolesbinarios

## Threads

¿En qué momento se anota la raíz A? En preorden se obtiene A B D E C F, mientras que en postorden se obtiene D E B F C A. Con los mismos 6 nodos se forman 3 listas distintas. ¿Dónde se coloca A en inorden?

#ReoxLab

## Facebook

¿Por qué se anota D antes que B si para llegar a D se pasa por B?

En inorden se recorre primero el subárbol izquierdo. Por lo tanto, se anota D, se regresa a B y se anota B antes de continuar con E. Al aplicar la misma regla a todo el árbol se obtiene D B E A C F.

En la simulación con Python se recorren los mismos 6 nodos en 3 órdenes distintos. La altura se mantiene en 3 niveles.

#ReoxLab #recursividad #python

## YouTube

### Título

¿Cómo se obtienen 3 listas distintas con los mismos 6 nodos? | Piensa recursivo

### Descripción

En un árbol binario se puede anotar la raíz antes de recorrer los dos subárboles, entre ambos recorridos o al final. Al aplicar cada regla de manera recursiva en Python se obtienen las siguientes listas.

Preorden · A B D E C F
Inorden · D B E A C F
Postorden · D E B F C A

En cada recorrido se anotan los 6 nodos una sola vez. La altura se mide contando los niveles desde la raíz hasta una de las hojas más lejanas. En el camino A, B, D se cuentan 3 niveles.

#ReoxLab #python #recursividad #arbolesbinarios

## X

¿Cuándo se anota la raíz A? Con los mismos 6 nodos se obtienen 3 listas distintas.

Preorden · A B D E C F
Inorden · D B E A C F
Postorden · D E B F C A

La altura del árbol se mantiene en 3 niveles.

#ReoxLab #python

## Nota para revisión fuera de los textos de publicación

Se deja el [código completo](src/arbol/arbol.py) para enlazarlo en la descripción de YouTube en cuanto se verifique una dirección pública.
