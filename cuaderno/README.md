# `cuaderno/` · La clase

**Es la parte principal del día.** Aquí sigues la explicación y haces los ejercicios.

| | |
|---|---|
| **¿La necesito?** | Sí, todos |
| **¿Dónde se ejecuta?** | En VS Code, con el kernel **Curso agentes (.venv)** |
| **¿Llama al modelo?** | Los agentes y el supervisor, sí. Los servidores MCP, no: los cinco primeros ejercicios del segundo laboratorio funcionan sin modelo |

## Archivos
| Archivo | Para qué |
|---|---|
| `codigo_sesion09.ipynb` | **Abre este.** El código de clase, los dibujos de cada grafo, qué hace cada línea y los ejercicios |
| `soluciones_sesion09.ipynb` | Los ejercicios resueltos. Míralo solo después de intentarlo |

## Pasos
1. Abre `codigo_sesion09.ipynb`.
2. Arriba a la derecha elige el kernel **Curso agentes (.venv)**.
3. Ejecuta las celdas **en orden**, de arriba abajo, con Mayús+Intro.

## Cómo hacer un ejercicio
1. Lee el enunciado y mira el **dibujo**, si lo hay.
2. Sigue el **paso a paso**: dice exactamente qué tocar.
3. Cambia solo eso. Casi siempre son los tres puntos `...`, y nunca hay que escribir más de una línea.
4. Ejecuta la celda y, después, la de **comprobación** que tiene debajo.

| Sale | Significa |
|---|---|
| `✔ … correcto` | Hecho. Pasa al siguiente |
| `✘ … todavía no. Pista: …` | Sigue la pista. Mientras no lo resuelvas, es normal verlo |
| Un error largo en rojo | Suele ser que quedan los `...` sin cambiar. Lee la última línea |

¿Se te resiste uno? Pasa al siguiente: solo dependen de las celdas de clase.

## Si algo falla
| Síntoma | Arreglo |
|---|---|
| `NameError: name '…' is not defined` | Falta ejecutar una celda anterior. Reinicia el kernel y ejecuta desde el principio |
| `Faltan en el .env: […]` | Añade esas variables a tu `.env` y vuelve a ejecutar la celda de preparación |
| `Unknown tool: …` | El servidor no conoce esa herramienta: falta la línea `@servidor.tool()` justo encima de `def` |
| `Error executing tool …` | El fallo está dentro de la función de la herramienta. Suele ser que quedan los `...` sin cambiar |
| El servidor no contesta | Mira `mcp_servidor.log`, en esta carpeta: ahí está la causa |
| `tools_mcp is not defined` | Ejecuta la celda «El agente usa el servidor» |
| Error 429 | La cuota es compartida: espera un minuto y repite la celda |

## Qué archivos se crean aquí
`servidor_caja.py` (tu servidor), `finanzas.py`, `politica.txt` y `mcp_servidor.log`. **`servidor_caja.py` es parte de tu entrega:** guárdalo con el commit.
