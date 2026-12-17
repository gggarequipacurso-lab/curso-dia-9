"""Sesión 9 · Un supervisor con dos especialistas.

                 ┌──► Créditos   (calcula cuotas)
  Supervisor ────┤
                 └──► Normativa  (lee la política)

Llama al modelo: necesita el .env de la sesión 4.
Ejecutar con:  python supervisor.py
"""
import os

from dotenv import find_dotenv, load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.tools import tool

from finanzas import calcular_cuota

load_dotenv(find_dotenv(usecwd=True), override=True)
llm = init_chat_model(os.environ["LLM_MODEL"])


# ------------------------------------------------ 1. Las herramientas de los especialistas
@tool
def simular_cuota(monto: float, tea: float, plazo: int) -> str:
    """Cuota mensual. tea: 28 % es 0.28. plazo en meses."""
    return f"Cuota: S/ {calcular_cuota(monto, tea, plazo):,.2f}"


@tool
def buscar_politica(consulta: str) -> str:
    """Devuelve la política de créditos de la Caja, para buscar en ella."""
    with open("politica.txt", encoding="utf-8") as archivo:
        return archivo.read()


# ------------------------------------------------ 2. Los especialistas: dos agentes sencillos
ag_credito = create_agent(model=llm, tools=[simular_cuota],
                          system_prompt="Eres especialista en créditos y cuotas.")
ag_normas = create_agent(model=llm, tools=[buscar_politica],
                         system_prompt="Eres experto en la política de créditos. "
                                       "Responde solo con lo que dice la política.")


def hablar_con(especialista, nombre, texto, pasos=10):
    """Le pregunta a un especialista. Si falla, avisa y devuelve una frase útil."""
    print(f"  [{nombre}] recibe: {texto}")
    try:
        r = especialista.invoke({"messages": [("user", texto)]}, {"recursion_limit": pasos})
        return r["messages"][-1].content              # solo la conclusión
    except Exception as error:
        print("  AVISO:", nombre, type(error).__name__)
        return "ERROR: " + nombre + " no está disponible. Contesta con el resto y di qué falta."


# ------------------------------------------------ 3. Cada especialista, dentro de una herramienta
@tool
def consultar_creditos(consulta: str) -> str:
    """Calcula cuotas. Pasa siempre monto, plazo y TEA."""
    return hablar_con(ag_credito, "Créditos", consulta)


@tool
def consultar_normativa(consulta: str) -> str:
    """Responde sobre la política de créditos."""
    return hablar_con(ag_normas, "Normativa", consulta)


# ------------------------------------------------ 4. El supervisor
supervisor = create_agent(model=llm, tools=[consultar_creditos, consultar_normativa],
                          system_prompt="Coordinas un equipo. Reparte la pregunta "
                                        "entre tus herramientas y une las respuestas.")

if __name__ == "__main__":
    pregunta = "¿Cuota de S/ 8,000 a 12 meses con TEA 32 %? ¿Puedo adelantar cuotas?"
    print("ASESOR:", pregunta)
    r = supervisor.invoke({"messages": [("user", pregunta)]}, {"recursion_limit": 15})
    print("SUPERVISOR:", r["messages"][-1].content)
