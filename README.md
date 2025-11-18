# Exámenes de Ahorcado - IES Fernando Aguilar Quignon

Este repositorio contiene dos implementaciones del clásico juego del Ahorcado, desarrolladas como práctica para el curso de 1º DAW (2024-2025) en el IES Fernando Aguilar Quignon. Los ejercicios fueron realizados para practicar programación de cara a un examen real.

## Descripción

- **Propósito:**
  - Practicar lógica de programación y manejo de cadenas en Python.
  - Simular el entorno de un examen real de programación.
  - Mejorar habilidades resolviendo problemas clásicos.

- **Archivos incluidos:**
  - `ahorcado.py`: Versión básica y funcional del juego.
  - `ahorcado_resuelto.py`: Versión extendida y completamente resuelta, con más funcionalidades y mejor experiencia de usuario.

## ¿Cómo funciona el código?

### `ahorcado.py` (Versión básica)

- El programa elige una palabra secreta al azar de una lista corta.
- El usuario debe adivinar la palabra letra a letra o escribiendo la palabra completa.
- Cada fallo resta un punto de la puntuación inicial (10 intentos).
- El juego termina cuando se adivina la palabra o se agotan los intentos.

**Fragmento clave:**
```python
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
```

### `ahorcado_resuelto.py` (Versión avanzada y recomendada)

- Incluye una lista extensa de palabras relacionadas con comida.
- Permite jugar varias rondas y muestra estadísticas al final.
- El usuario puede adivinar letra a letra o la palabra completa.
- Se gestionan los intentos y se informa del progreso en cada ronda.
- Al finalizar, se muestra el porcentaje de aciertos.

**Fragmento clave:**
```python
while p_secreta != adivinar_palabra and intentos > contador_intentos:
    contador_intentos += 1
    revelacion = ""
    letra = input(f"\nIngresa una letra o la palabra a adivinar: ")
    if len(letra) > 1:
        if letra == p_secreta:
            break
        else:
            print(f'No es esa la palabra secreta')
    if letra in p_secreta:
        for i, j in zip(p_secreta, adivinar_palabra):
            if i == letra:
                revelacion += letra
            else:
                revelacion += j
        adivinar_palabra = revelacion
    print(f'Intento {contador_intentos}: {adivinar_palabra}')
```

## Recomendación

Se recomienda usar `ahorcado_resuelto.py` para una experiencia más completa y realista, ya que implementa control de rondas, estadísticas y una mayor variedad de palabras.

## Ejecución

1. Asegúrate de tener Python instalado.
2. Ejecuta el archivo deseado desde la terminal:
   ```powershell
   python ahorcado_resuelto.py
   # o
   python ahorcado.py
   ```

---

**Autor:** Sergio (1º DAW, 2024-2025)
**Centro:** IES Fernando Aguilar Quignon
