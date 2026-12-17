"""Sesión 9 · Un agente con herramientas del servidor MCP y propias.

Llama al modelo: necesita el .env de la sesión 4.
Ejecutar con:  python agente_mcp.py
"""
import asyncio
import os
import sys

from dotenv import find_dotenv, load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from mcp import StdioServerParameters

from puente_mcp import cargar_tools_mcp

load_dotenv(find_dotenv(usecwd=True), override=True)
llm = init_chat_model(os.environ["LLM_MODEL"])
PARAMS = StdioServerParameters(command=sys.executable, args=["servidor_caja.py"])
AGENCIAS = {"arequipa": "Cercado, Cayma y Yanahuara", "cusco": "El Sol", "tacna": "Centro"}   # inventado


@tool
def buscar_agencia(ciudad: str) -> str:
    """Agencias de la Caja en una ciudad."""
    return AGENCIAS.get(ciudad.lower(), "ERROR: no hay agencias en esa ciudad.")


async def main():
    tools_mcp = await cargar_tools_mcp(PARAMS)                       # las del servidor
    agente = create_agent(model=llm, tools=tools_mcp + [buscar_agencia])   # y la nuestra

    pregunta = "¿Qué TEA tiene el crédito MYPE? ¿Y qué agencias hay en Cusco?"
    print("PERSONA:", pregunta)
    r = await agente.ainvoke({"messages": [("user", pregunta)]}, {"recursion_limit": 12})
    for m in r["messages"]:
        if m.type == "tool":
            print("  herramienta:", m.name, "->", m.content)
    print("AGENTE:", r["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
