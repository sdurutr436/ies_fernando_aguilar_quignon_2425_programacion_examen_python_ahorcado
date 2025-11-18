from random import choice

palabras_secretas = [
    "pizza", "hamburguesa", "espaguetis", "sushi", "taco",
    "burrito", "ensalada", "sopa", "lasagna", "empanada",
    "croqueta", "arroz", "paella", "tortilla", "ceviche",
    "falafel", "hummus", "quesadilla", "tarta", "pastel",
    "chocolate", "fresa", "manzana", "banano", "sandía",
    "mango", "naranja", "papaya", "limon",
    "melocoton", "aguacate", "berenjena", "calabacin", "zanahoria",
    "brocoli", "pepino", "pimiento", "ajo",
    "tomate", "cebolla", "patata", "pollo", "cerdo",
    "ternera", "salchicha", "chorizo", "jamon", "queso",
    "yogur", "helado", "bizcocho", "galleta", "caramelo",
    "macarrones", "ravioli", "lasaña", "sandwich", "panqueque"
]

eleccion = "" # Elección de si quiero continuar o no (s) o (n)
contador_rondas = 0 # Contador de rondas que llevo
ganar = 0 # Contador de rondas ganadas

if __name__ == "__main__":
    
    #Inicio del programa
    print(f'¡Bienvenido al juego del Ahorcado!\n'
          f'Tu objetivo es adivinar la palabra secreta, ya sea letra por letra o en su totalidad\n'
          f'Cada vez que aciertes, la letra o la palabra completa se revelarán.\n'
          f'Pero ten cuidado: si te equivocas, perderás una oportunidad. Tienes un máximo de 6 intentos.\n'
          f'¡Mucha suerte, y que comienze el desafio!')
    print("-" * 20)
    
    # Elección vacia actualmente, por lo que entra al bucle    
    while eleccion != "n":
        
        # Elección de las palabras y los (-) que deben de pintarse correspondiente a la longitud de la palabra
        p_secreta = choice(palabras_secretas)
        adivinar_palabra = "-" * len(p_secreta)
        
        # Intentos por ronda
        intentos = 6
        contador_intentos = 0
        
        # Contador de rondas para ir sumando
        contador_rondas += 1
        bandera_salida = False # Flag para verificar si estoy poniendo (s) o (n) y sino continua preguntando
        
        # Pintamos la ronda por la que vamos
        print(f'Ronda {contador_rondas}')
        print(f'-' * 5)
        
        # Mientras la palabra secreta no sea igual que la palabra a adivinar y los intentos que lleva en usuario
        # sean menores que los intentos de los que dispone seguirá repitiendo el bucle
        while p_secreta != adivinar_palabra and intentos > contador_intentos:

            # Variable para acumular las letras o los guiones acertados y aumento el contador de intentos en 1 
            # ya que comenzamos en el intento 1
            contador_intentos += 1
            revelacion = ""
            letra = input(f"\nIngresa una letra o la palabra a adivinar: ")
            
            # Verificamos que la letra introducida es una palabra para ver si puede acertar a la primera 
            # o terminar el intento
            if len(letra) > 1:
                if letra == p_secreta:
                    break

            # Si falla continua e imprime error
                else:
                    print(f'No es esa la palabra secreta')

            # Si la letra intorducida está en la palabra a adivinar entra a la condición
            if letra in p_secreta:
                
                # Recorro ambas cadenas para ir comparando si la letra en la var (i) es la misma que la letra 
                # sino, al recorrer también la palabra a adivinar, irá añadiendo a la variable auxiliar (revelacion)
                # la letra o el guión
                for i, j in zip(p_secreta, adivinar_palabra):
                    
                # Aumento el contador de intentos y reconvierto la palabra que en un principio eran guiones
                # a la nueva obtenida con el fin de recorrerla de nuevo sin repetir nada
                    if i == letra:
                        revelacion += letra
                    else:
                        revelacion += j

                # Asigno para volver a recorrer el bucle con la palabra que se ha generado nueva en revelación
                adivinar_palabra = revelacion
            
            # Imprimir los intentos y el progreso de la palabra
            print(f'Intento {contador_intentos}: {adivinar_palabra}')
        
        # Si el intento es igual a la palabra o la palabra reconstruida es igual que la palabra secreta imprimo que ha ganado, 
        # en cuantos intentos y añado a un acumulador de rondas ganadas cuantas ha ganado por ahora
        if (letra == p_secreta or adivinar_palabra == p_secreta) and contador_intentos <= intentos:
            print(f'¡Enhorabuena! Has acertado en {contador_intentos} intentos.')
            ganar += 1
        else:
            print(f'Se te han agotado los intentos. La palabra secreta era: {p_secreta}')

        # Condición bandera para ver si estoy introduciendo correctamente las 2 letras
        # que pido ya sea (s) para continuar o (n) para salir        
        while bandera_salida != True:
            eleccion = input(f'¿Quieres volver a jugar s/n? ')
            if eleccion == "n" or eleccion == "s":
                bandera_salida = True

    # Fuera del bucle se imprimen las estadisticas finales
    porcentaje_ganados = (ganar * 100) / contador_rondas
    print(f'Estadisticas del juego:')
    print(f'Rondas jugadas: {contador_rondas}')    
    print(f'Has acertado el: {porcentaje_ganados:.2f}% de {contador_rondas} rondas')