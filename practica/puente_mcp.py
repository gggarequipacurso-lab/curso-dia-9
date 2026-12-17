"""Sesión 9 · El adaptador: convierte las herramientas de un servidor MCP en herramientas para un agente.

No se ejecuta solo: lo usa agente_mcp.py. No hace falta entenderlo por dentro.
"""
from langchain_core.tools import StructuredTool
from mcp import Client
from mcp.client.stdio import stdio_client


async def cargar_tools_mcp(params):
    """Pregunta al servidor qué herramientas tiene y devuelve una lista para create_agent."""
    registro = open("mcp_servidor.log", "a", encoding="utf-8")

    async with Client(stdio_client(params, errlog=registro)) as c:
        definiciones = (await c.list_tools()).tools

    def convertir(definicion):
        async def llamar(**datos):               # se ejecuta cuando el agente pide la herramienta
            async with Client(stdio_client(params, errlog=registro)) as c:
                res = await c.call_tool(definicion.name, datos)
            return res.content[0].text
        return StructuredTool(name=definicion.name, description=definicion.description,
                              args_schema=definicion.input_schema, coroutine=llamar)

    return [convertir(d) for d in definiciones]
