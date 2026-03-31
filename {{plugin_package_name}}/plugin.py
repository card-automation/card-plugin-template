from card_automation_server.ioc import Resolver
from card_automation_server.plugins.setup import AutoDiscoverPlugins

from {{plugin_package_name}}.config import Config


class {{plugin_class_name}}(AutoDiscoverPlugins):
    def __init__(self, resolver: Resolver):
        self._resolver = resolver
        super().__init__(resolver)
        self._config = self._resolver.singleton(Config)
