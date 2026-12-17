# Día 9 · Multiagente y servidores MCP

Programa **Desarrollo de Agentes de IA y Automatización Inteligente** · Caja Arequipa

Hoy un supervisor reparte el trabajo entre dos especialistas, y publicamos nuestras herramientas en un servidor para que las use cualquier programa.

## ¿Qué parte uso?

| Si quieres… | Usa | ¿Hace falta? |
|---|---|---|
| **Seguir la clase y hacer los ejercicios** | [`cuaderno/`](cuaderno/) | **Sí, empieza aquí** |
| Ver los programas completos, en la terminal | [`practica/`](practica/) | No, es para ampliar |
| Los documentos de la entidad | [`datos/`](datos/) | Ya está lista: no hay que tocarla |

Cada carpeta tiene su `README.md`: para qué sirve, los pasos, qué deberías ver y qué hacer si falla.

## Las palabras de hoy

| En clase decimos | Nombre técnico | Qué es |
|---|---|---|
| El supervisor | Agente supervisor | Reparte la pregunta entre especialistas y junta las respuestas |
| Un especialista | Agente especialista | Un agente sencillo que hace una sola cosa |
| El servidor | Servidor MCP | Un programa que ofrece herramientas a otros programas |
| El mensajero | Cliente MCP (`Client`) | Pregunta «¿qué tienes?» y pide «usa esta» |
| Publicar | `@servidor.tool()` | La línea que hace visible una función para los demás |

```text
 TU PROGRAMA                CLIENTE                    SERVIDOR
 (el cuaderno)              (el mensajero)             (servidor_caja.py)
 modelo y agente  ◄──────►  Client          ◄──────►  las herramientas
```

## Qué hay en este repositorio

| Archivo | Qué es |
|---|---|
| `cuaderno/codigo_sesion09.ipynb` | El código de las diapositivas, listo para ejecutar, y los laboratorios con celdas para resolverlos |
| `cuaderno/soluciones_sesion09.ipynb` | El mismo cuaderno con los ejercicios resueltos. Míralo después de intentarlo |
| `practica/supervisor.py` | Para ampliar: un supervisor con dos especialistas |
| `practica/servidor_caja.py` | El servidor MCP de la Caja (lo arrancan los dos programas siguientes) |
| `practica/probar_servidor.py` | Para ampliar: prueba el servidor, sin modelo. Funciona sin `.env` |
| `practica/agente_mcp.py` | Para ampliar: un agente con herramientas del servidor y propias |
| `practica/puente_mcp.py` | El adaptador entre el servidor y el agente |
| `practica/finanzas.py` | El módulo de la sesión 1 |
| `practica/politica.txt` | La política de créditos que ofrece el servidor |
| `datos/corpus/` | Los documentos de la entidad |
| `datos/politica.txt` | Copia de la política de créditos, para el servidor MCP |
| `.env.example` | Las variables que necesita tu `.env`, sin valores |
| `requirements_ejemplo.txt` | Todas las librerías usadas hasta hoy, con versiones fijadas |

> Este repositorio es de consulta. Tu trabajo lo haces en **tu propia carpeta**, la que creaste el día 1.

## Antes de empezar (Windows)

**1 · Descarga el material.** En esta página: **Code > Download ZIP**. Descomprímelo dentro de `C:\cursos\curso-agentes`.

**2 · Activa tu entorno** e instala lo nuevo
```
cd C:\cursos\curso-agentes
code .
.venv\Scripts\Activate.ps1
python -m pip install mcp==2.3.0
python -m pip freeze > requirements.txt
```

**3 · Revisa tu `.env`.** Es el de la sesión 4. Compáralo con `.env.example` por si falta alguna variable. La primera celda del cuaderno debe decir `Entorno listo`.

### Errores típicos
| Síntoma | Arreglo |
|---|---|
| El servidor no contesta | Mira `mcp_servidor.log`: ahí está la causa |
| `Unknown tool: …` | Falta la línea `@servidor.tool()` justo encima de `def` |
| `Error executing tool …` | El fallo está dentro de la función de la herramienta |
| Error 429 | La cuota es compartida: espera un minuto y repite la celda |
| `ModuleNotFoundError` de una librería | Kernel equivocado (*Select Kernel* > **Curso agentes (.venv)**) o instalada sin el `.venv` activado |
| VS Code pide instalar `ipykernel` en «Python 3.1x» (*Running cells with … requires the ipykernel package*) | No instales nada: está usando otro Python. Pulsa el nombre del kernel (arriba a la derecha) > *Select Another Kernel* > *Jupyter Kernel* > **Curso agentes (.venv)** (o *Python Environments* > `.venv`) |

## Laboratorio 1 (20 min): supervisor con dos especialistas
**Objetivo:** Ver cómo reparte el supervisor y escribir la línea que conecta a un especialista

Se hace en el cuaderno, con ejercicios cortos que van de menos a más. Cada uno tiene su comprobación: dice ✔ o te da una pista.

1. **Ejecuta y mira:** El supervisor reparte el trabajo (3 min)
2. **Ejecuta y mira:** Lo que cuesta dividir (4 min)
3. **Cambia un valor:** Habla directamente con el especialista (3 min)
4. **Completa los huecos:** ¿A quién le preguntas? (4 min)
5. **Escríbelo tú:** Mete a un especialista en una herramienta (6 min)
6. **Reto opcional:** Provoca un fallo controlado (5 min)

**Entrega:** Tu cuaderno con los ejercicios 3 a 5 en ✔ y commit local.

## Laboratorio 2 (30 min): tu servidor MCP, consumido por tu agente
**Objetivo:** Publicar una herramienta en un servidor y usarla desde un agente

Se hace en el cuaderno, con ejercicios cortos que van de menos a más. Cada uno tiene su comprobación: dice ✔ o te da una pista.

1. **Ejecuta y mira:** Un servidor y su mensajero (4 min)
2. **Cambia un valor:** Cambia un dato del servidor (4 min)
3. **Completa los huecos:** Termina una herramienta (5 min)
4. **Completa los huecos:** Un mensaje que ayude (5 min)
5. **Escríbelo tú:** Publica tu herramienta (5 min)
6. **Escríbelo tú:** Un agente con las dos listas (6 min)
7. **Reto opcional:** ¿Qué ofrece el servidor? (5 min)

**Entrega:** Tu cuaderno con los ejercicios en ✔ y servidor_caja.py, con commit local: es el entregable del bloque 5.

## Para ampliar: los programas completos
No hacen falta para seguir la sesión: son versiones más largas, para quien quiera ver cómo queda todo junto.
Con el `.venv` activado, desde la carpeta de este repositorio:
```
cd practica
python supervisor.py
python probar_servidor.py
python agente_mcp.py
```

Todos los datos del curso son sintéticos.
