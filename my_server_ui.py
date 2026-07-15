from prefab_ui.app import PrefabApp
from prefab_ui.components import Column, Heading, Text, Badge, Row
from fastmcp import FastMCP

mcp =  FastMCP("Demo")

@mcp.tool(app=True)
def greet(name: str) -> PrefabApp:
    """ greet someone with as visual card."""
    with Column(gap=4,css_class='p-6') as v:
        Heading(f"Hello, {name}!!")
        with Row(gap=2,align='center'):
            Text("Status")
            Badge("Greeted",variant='success')

    return PrefabApp(view=v)