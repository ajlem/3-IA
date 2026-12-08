# Prácticas de Inteligencia Artificial

Repositorio que recopila las tres prácticas realizadas para la asignatura de **Inteligencia Artificial** (3er curso del Grado en Ingeniería Informática). 

## Estructura del repositorio

```text
.
├── Entrega1/          # Algoritmos de Búsqueda (DFS, A*, Minimax)
│   ├── base/          # Clases base proporcionadas por el profesorado (Juego, Agente)
│   ├── practica/      # Implementación de los agentes y lógica del laberinto
├── Entrega2/          # Aprendizaje por Refuerzo (Q-Learning y SARSA)
│   ├── base/          # Clases base del entorno (de nuevo, proporcionadas por el profesorado)
│   ├── reinforcement/ # Implementación de los agentes RL y el entorno
└── Entrega3/          # Machine Learning (Clasificación de cubierta forestal)
    ├── Practica3.ipynb # Jupyter Notebook con el EDA y entrenamiento
```

---

## Práctica 1: Algoritmos de Búsqueda en Laberinto
El objetivo es mover a un agente (con acciones de *mover*, *botar* y *poner pared*) a través de un laberinto hasta llegar a la meta. Se implementaron y compararon tres estrategias de búsqueda:

*   **DFS (Búsqueda en Profundidad):** Encuentra una solución rápidamente, pero sin garantizar que sea óptima. Consume menos memoria al explorar un solo camino.
*   **A\* (A-Estrella):** Utiliza una cola de prioridad y una heurística (Distancia de Manhattan) para encontrar el camino más corto. Es mucho más eficiente y óptimo que DFS.
*   **Minimax con poda Alpha-Beta:** Adaptación del algoritmo para un entorno de adversario simulado (asumiendo que el oponente intenta bloquear el camino).

## Práctica 2: Aprendizaje por Refuerzo (SARSA)
Partiendo del mismo entorno de laberinto, se sustituyó la búsqueda clásica por un agente basado en **Reinforcement Learning**. 
*   **Implementación:** Se trabajó con el algoritmo **SARSA** (on-policy) y se comparó con la implementación original de **Q-Learning** (off-policy).
*   **Detalles clave:** El agente aprende mediante una política *epsilon-greedy*. La diferencia fundamental radica en que SARSA actualiza el valor Q usando la acción realmente tomada en el siguiente estado, mientras que Q-Learning usa el valor máximo posible.
*   **Adaptación a posiciones nuevas:** Se implementaron métodos (`check_win_all`, `get_all_start_positions`) para verificar que el agente entrenado es capaz de llegar a la meta desde *cualquier* celda de inicio válida del laberinto, comprobando así una convergencia real.

## Práctica 3: Machine Learning - Clasificación Forestal
Esta práctica consistió en un análisis exploratorio de datos (EDA) y la creación de modelos predictivos para clasificar el tipo de cubierta forestal (Forest Cover Type) a partir de variables cartográficas (elevación, sombras, tipos de suelo, etc.).

*   **Dataset:** 581.012 filas y 55 columnas (disponible en Kaggle).
*   **Análisis (EDA):** Se detectaron desbalanceos en las clases y se analizaron las correlaciones entre variables (destacando `Elevation` como la característica más predictiva).
*   **Modelos evaluados:** Perceptron, Regresión Logística, SVM (Support Vector Machines), Árboles de Decisión y Random Forests.
*   **Resultados:** Los modelos lineales (Perceptron, Regresión Logística) obtuvieron un rendimiento bajo (accuracy ~60-68%) al no capturar relaciones complejas. **Random Forests** fue el claro ganador con un **~93.6% de accuracy**, demostrando ser el más robusto ante el gran número de características y el desbalanceo de las clases.

## Tecnologías y Herramientas
*   **Lenguaje principal:** Python
*   **Entorno Gráfico (Prácticas 1 y 2):** Pygame
*   **Análisis y ML (Práctica 3):** Scikit-learn, Pandas, NumPy, Matplotlib, Seaborn
*   **Entorno de desarrollo:** Jupyter Notebook (P3) / PyCharm (P1 y P2)