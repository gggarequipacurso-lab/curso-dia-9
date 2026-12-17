# `practica/` · Los programas completos

**Lo de clase, en archivos `.py` que se ejecutan en la terminal.** Sirve para ver cómo queda todo junto.

| | |
|---|---|
| **¿La necesito?** | No para seguir la clase. Es para ampliar |
| **¿Dónde se ejecuta?** | En la terminal, con el `.venv` activado y **dentro de `practica/`** |

## Archivos, en el orden en que conviene leerlos
| Orden | Archivo | Qué hace | ¿Llama al modelo? |
|---|---|---|---|
| 1 | `supervisor.py` | Un supervisor reparte la pregunta entre dos especialistas | Sí |
| 2 | `servidor_caja.py` | El servidor MCP de la Caja. **No se ejecuta a mano**: lo arrancan los dos siguientes | No |
| 3 | `probar_servidor.py` | Pregunta al servidor qué tiene y usa una herramienta | **No.** Funciona sin `.env` y sin internet |
| 4 | `agente_mcp.py` | Un agente con herramientas del servidor y propias | Sí |
| — | `puente_mcp.py` | El adaptador entre el servidor y el agente. No hace falta entenderlo por dentro | No |
| — | `finanzas.py`, `politica.txt` | La función de la cuota y la política de créditos | No |

## Pasos
Desde la carpeta de este repositorio:
```
cd practica
python supervisor.py
python probar_servidor.py
python agente_mcp.py
```

## Qué deberías ver
`probar_servidor.py` da siempre lo mismo:
```
2 · Usa cuota_referencia
    consumo -> Cuota: S/ 760.13
    hipoteca -> ERROR: usa consumo, credito_mype o vehicular.
```
| Programa | Señal de que ha ido bien |
|---|---|
| `supervisor.py` | Qué encargo recibe cada especialista y una sola respuesta con las dos partes |
| `agente_mcp.py` | Dos herramientas usadas: `tasa_producto`, del servidor, y `buscar_agencia`, propia |

## Prueba a cambiar algo
| En | Cambia | Qué pasa |
|---|---|---|
| `servidor_caja.py` | La tasa de `credito_mype` | Los dos programas que lo usan ven el dato nuevo, sin tocarlos |
| `supervisor.py` | Borra «Pasa siempre monto, plazo y TEA» | Puede que el encargo llegue incompleto y el especialista tenga que preguntar |

## Si algo falla
| Síntoma | Arreglo |
|---|---|
| El servidor no contesta | Mira `mcp_servidor.log`: ahí está la causa. Suele ser un error al escribir en `servidor_caja.py` |
| `FileNotFoundError: politica.txt` | No estás dentro de `practica/` |
| `KeyError: 'LLM_MODEL'` | No encuentra tu `.env`, o le falta esa línea |
| Error 429 | La cuota es compartida: espera un minuto y repite |
