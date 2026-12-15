from dataclasses import dataclass


@dataclass(frozen=True)
class Nodo:
    """Representa una letra y sus hijos izquierdo y derecho, vacíos por omisión."""
    letra: str
    izq: Nodo | None = None
    der: Nodo | None = None


raiz = Nodo("A", Nodo("B", Nodo("D"), Nodo("E")), Nodo("C", der=Nodo("F")))


def recorrer(orden, inicio=raiz):
    """Devuelve las letras desde inicio según el orden indicado. Un hijo ausente se omite."""
    lista = []

    def visitar(nodo):
        """Añade a lista el subárbol de nodo en el orden elegido. No devuelve valor."""
        if nodo is None:
            return
        if orden == "Inorden":
            visitar(nodo.izq)
            lista.append(nodo.letra)
            visitar(nodo.der)
        elif orden == "Preorden":
            lista.append(nodo.letra)
            visitar(nodo.izq)
            visitar(nodo.der)
        elif orden == "Postorden":
            visitar(nodo.izq)
            visitar(nodo.der)
            lista.append(nodo.letra)
        else:
            raise ValueError(orden)

    visitar(inicio)
    return "".join(lista)


def altura(nodo):
    """Devuelve los niveles del camino más largo desde nodo. El árbol vacío mide cero."""
    return 0 if nodo is None else 1 + max(altura(nodo.izq), altura(nodo.der))


listas = {nombre: recorrer(nombre) for nombre in ("Preorden", "Inorden", "Postorden")}
if __name__ == "__main__":
    print(listas, len(set(listas["Preorden"])), len(set(listas.values())), altura(raiz))
