cebadas_normal = 20

class Mate:
    """
    Vamos a construir el mate. Para eso, declarar una clase Mate que tenga las siguientes
    características:
    - No tome parámetros en su constructor. Al iniciarse, un mate puede ser cebado 20 veces
    sin lavarse.
    - Tenga un método `cebar`.
    - Tenga un método `lavado`, que devuelva `True` si el mate está lavado, `False` si no.
    - Tenga un método `cambiar_yerba`, que devuelva el mate a su estado inicial con 20
    cebadas nuevas. No importa si está lavado o le quedan cebadas, al cambiar la yerba siempre
    se vuelve a las 20 cebadas
    """
    def __init__(self):
        self.cebadas = cebadas_normal

    def cebar(self):
        if self.cebadas > 0:
            self.cebadas -= 1

    def lavado(self):
        if self.cebadas <= 0:
            # este parametro nunca deberia de dar menor que cero pero, preventibamente lo contemplo.
            return True
        else:
            return False
        
    def cambiar_yerba(self):
        self.cebadas = cebadas_normal

class Mateador:
    """
    - El constructor toma 3 parámetros:
    1. Un nombre (`string`).
    2. Si acepta mates lavados (`bool`).
    3. Cantidad de mates a tomar (`int`).
    - Un método `cebar_y_tomar`, que tome a un mate de parámetro, lo cebe, y lo tome.
    Si el mate está lavado y el mateador no acepta mates lavados, no debe cebarlo ni tomarlo (si el mateador acepta lavados lo toma igual).
    - Un método `mates_tomados` que devuelva el número de mates tomados.
    - Un método gracias que devuelva `True` si tomó todos los mates deseados
     (el pasado en el constructor),`False` si no.
    """
    def __init__(self,nombre,acepta_lavado,cantidad_a_tomar):
        self.nombre = nombre
        self.acepta_lavado = acepta_lavado
        self.cantidad_a_tomar = cantidad_a_tomar
        self.mates_ya_tomados = 0

    def cebar_y_tomar(self,mate):
        if self.acepta_lavado == True or mate.lavado() == False:
            mate.cebar()
            self.mates_ya_tomados += 1

    def mates_tomados(self):
        return self.mates_ya_tomados
    
    def gracias(self):
        if self.cantidad_a_tomar == self.mates_ya_tomados:
            return True
        else:
            return False

def ronda_de_mates(tomadores : list[Mateador], mate : Mate) -> int:
    """
Construir una función, `ronda_de_mates`, que tome una lista de mateadores (lista de objetos mateadores) y un mate.
Debe funcionar de la siguiente forma:
- Se va pasando el mate en el orden de la lista, y cada mateador ceba y toma. Las reglas anteriores se
mantienen, si el mate está lavado y el mateador no acepta lavados, no lo toma.
- Cada mateador toma solo los mates deseados, no más ni menos.
- Al reiniciar la ronda, si el mate está lavado, se cambia la yerba.
- La función termina cuando todos los mateadores toman todos los mates y se termina la vuelta.
- La función retorna la cantidad de vueltas que se dieron.
    """

    vueltas = -1
    llenos = False
    while llenos == False:
        llenos = ronda(mate,tomadores)
        print(llenos)
        vueltas += 1
    return vueltas




def ronda(mate,tomadores):
    # antes de empezar una ronda asumo que estan todos satisfechos porque, si ninguno tomo ya se que estan todos satisfechos.
    satisfechos = True
    if mate.lavado() == True:
        mate.cambiar_yerba()
    for iterador in range(len(tomadores)):
        if tomadores[iterador].gracias() == False:
            tomadores[iterador].cebar_y_tomar(mate)
            satisfechos = False
    return satisfechos