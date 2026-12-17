"""Sesión 9 · Prueba el servidor de la Caja, sin modelo.

No llama a ninguna API: funciona sin .env y sin internet.
Ejecutar con:  python probar_servidor.py
Si algo falla, la causa está en mcp_servidor.log.
"""
import asyncio
import sys

from mcp import Client, StdioServerParameters
from mcp.client.stdio import stdio_client

# Cómo se arranca el servidor: con este mismo Python, ese archivo
PARAMS = StdioServerParameters(command=sys.executable, args=["servidor_caja.py"])


async def main():                 # en un .py, los await van dentro de una función async
    with open("mcp_servidor.log", "a", encoding="utf-8") as registro:
        async with Client(stdio_client(PARAMS, errlog=registro)) as c:
            print("1 · ¿Qué herramientas tienes?")
            lista = await c.list_tools()
            for h in lista.tools:
                print("   ", h.name, "|", h.description)

            print("2 · Usa cuota_referencia")
            for producto in ["consumo", "hipoteca"]:
                datos = {"producto": producto, "monto": 8000, "plazo": 12}
                res = await c.call_tool("cuota_referencia", datos)
                print("   ", producto, "->", res.content[0].text)

            print("3 · Dame el documento de la política")
            doc = await c.read_resource("docs://politica_creditos")
            print("   ", doc.contents[0].text[:60], "...")


if __name__ == "__main__":
    asyncio.run(main())           # arranca la función y espera a que termine
