"""Sesión 9 · El servidor MCP de la Caja: dos herramientas y un documento.

No se ejecuta a mano: lo arrancan probar_servidor.py y agente_mcp.py.
Ojo: aquí no se usa print. En este modo, la salida del programa es el canal por el que
habla con el cliente.
"""
from mcp.server.mcpserver import MCPServer

from finanzas import calcular_cuota

mcp = MCPServer(name="caja-herramientas", log_level="WARNING")
TASAS = {"consumo": 0.28, "credito_mype": 0.32, "vehicular": 0.16}   # política de créditos, sección 2
AVISO = "ERROR: usa consumo, credito_mype o vehicular."


@mcp.tool()
def tasa_producto(producto: str) -> str:
    """TEA de consumo, credito_mype o vehicular."""
    if producto not in TASAS:
        return AVISO
    return f"TEA: {TASAS[producto]:.0%}"


@mcp.tool()
def cuota_referencia(producto: str, monto: float, plazo: int) -> str:
    """Cuota con la TEA del producto. plazo en meses."""
    if producto not in TASAS:
        return AVISO
    cuota = calcular_cuota(monto, TASAS[producto], plazo)
    return f"Cuota: S/ {cuota:,.2f}"


@mcp.resource("docs://politica_creditos", mime_type="text/plain")
def politica_creditos() -> str:
    """La política de créditos, solo para leer."""
    with open("politica.txt", encoding="utf-8") as archivo:
        return archivo.read()


if __name__ == "__main__":        # al ejecutar el archivo, el servidor se queda escuchando
    mcp.run(transport="stdio")
