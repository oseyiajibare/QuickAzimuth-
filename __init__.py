# __init__.py for NewQuickAzimuthPlus plugin
def classFactory(iface):
    from .main import NewQuickAzimuthPlugin
    return NewQuickAzimuthPlugin(iface)
