# 🏓 Ping Py Pong (Arcade Pong Game)

Un clon clásico del juego arcade **Pong** desarrollado en Python utilizando el módulo `turtle` y los principios de la **Programación Orientada a Objetos (POO)**.

Este proyecto corresponde al **Día 22** del bootcamp *100 Days of Code: The Complete Python Pro Bootcamp* impartido por la Dra. Angela Yu en Udemy, desarrollado en **febrero de 2025**.

---

## 🎮 Descripción del Juego

Dos jugadores compiten controlando paletas en lados opuestos de la pantalla para rebotar una pelota y anotar puntos cuando el oponente no logra devolverla.

* La pelota acelera progresivamente con cada golpe de paleta, aumentando la dificultad conforme avanza el intercambio.
* El marcador lleva la cuenta de los puntos de ambos jugadores en tiempo real.

---

## 🧠 Conceptos Aplicados

* **Programación Orientada a Objetos (POO):** Diseño modular con clases y objetos independientes para cada elemento del juego.
* **Herencia:** Las clases `Paddle`, `Ball` y `Scoreboard` heredan de `turtle.Turtle`.
* **Detección de colisiones:** Rebote contra los bordes superior e inferior, colisiones con las paletas y detección de anotaciones cuando la pelota supera los límites laterales.
* **Control de eventos y animaciones:** Escucha de teclas en tiempo real (`onkeypress`) y control manual del refresco de pantalla (`tracer(0)` y `screen.update()`).

---

## 📂 Estructura del Proyecto

```text
ping-py-pong/
├── main.py            # Bucle principal del juego, configuración de pantalla y lógica de colisiones
├── paddle.py          # Clase Paddle: creación y movimiento vertical de las paletas
├── ball.py            # Clase Ball: movimiento, rebote, reinicio y aumento de velocidad
└── scoreboard.py      # Clase Scoreboard: marcador de puntos y actualización visual
```

---

## 🛠️ Requisitos e Instalación

1. Asegúrate de tener **Python 3** instalado (`turtle` forma parte de la biblioteca estándar de Python).
2. Clona el repositorio:
   ```bash
   git clone [https://github.com/juanchairez/ping-py-pong.git](https://github.com/juanchairez/ping-py-pong.git)
   ```
3. Entra a la carpeta del proyecto y ejecuta el juego:
   ```bash
   cd ping-py-pong
   python main.py
   ```

---

## 🕹️ Controles

| Jugador | Subir | Bajar |
| :--- | :---: | :---: |
| **Jugador Izquierdo** | `W` | `S` |
| **Jugador Derecho** | `Flecha Arriba (↑)` | `Flecha Abajo (↓)` |

---

## 📅 Créditos y Contexto

* **Curso:** *100 Days of Code: The Complete Python Pro Bootcamp* — Dra. Angela Yu (Udemy)
* **Módulo:** POO (Clases y Objetos)
* **Desarrollado:** Febrero 2025

algun dia programar fue algo... tengo fe en que ese dia sigue siendo hoy!
