from random import choice

def revelar_letras(palabra_oculta, palabra_ocultada):
    palabra_mostrar = ""
    for i, j in zip(palabra_oculta, palabra_ocultada):
        if i == letra:
            palabra_mostrar += letra
        else:
            palabra_mostrar += j
    return palabra_mostrar

if __name__ == "__main__":
    
    LISTA_PALABRAS = ["Perro", "Gato", "Loro", "Elefante"]
    palabra_oculta = choice(LISTA_PALABRAS).lower()
    palabra_ocultada = "_" * len(palabra_oculta)
    puntuacion = 10

    while palabra_oculta != palabra_ocultada and puntuacion > 0:
        letra = input(" ").lower()
        
        if letra == palabra_oculta:
            break
        
        if letra in palabra_oculta:
            revelacion = revelar_letras(palabra_oculta, palabra_ocultada)
            palabra_ocultada = revelacion
            
        else:
            print("Fallo\n")
            puntuacion -= 1
        
        print(f'{palabra_ocultada} | Tienes {puntuacion} intentos')
        
    print("WINNER" if revelacion == palabra_oculta or letra == palabra_oculta else "LOSER")