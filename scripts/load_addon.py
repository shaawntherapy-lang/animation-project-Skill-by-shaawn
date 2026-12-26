"""Blender içinde çalışır: MCP for Blender eklentisini yükler; sunucu kendiliğinden başlar."""
import importlib.util, pathlib, sys
p = pathlib.Path(__file__).resolve().parent.parent / "vendor/blender-mcp/addon.py"
spec = importlib.util.spec_from_file_location("blender_mcp_addon", p)
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)
m.register()
