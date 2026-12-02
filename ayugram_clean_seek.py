from base_plugin import BasePlugin
import importlib

__id__ = "ayugram_clean_seek"
__name__ = "AyuGram Clean Seek — Diagnostics"
__description__ = "Safe compatibility diagnostics for video seek rendering. Does not modify playback or UI."
__author__ = "Ilhom"
__version__ = "1.0.1-diagnostics"
__icon__ = "exteraPlugins/1"
__app_version__ = ">=12.5.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["media", "tools"]


class AyuGramCleanSeekPlugin(BasePlugin):
    """Diagnostic-only build. It intentionally installs no hooks."""

    def on_plugin_load(self):
        self.logger.info("AyuGram Clean Seek diagnostics started")

        try:
            hook_utils = importlib.import_module("hook_utils")
            exports = sorted(name for name in dir(hook_utils) if not name.startswith("_"))
            self.logger.info("hook_utils exports: " + ", ".join(exports))

            required = ("find_class", "get_method", "get_field", "get_private_field")
            for name in required:
                self.logger.info(
                    "hook_utils.%s: %s" %
                    (name, "available" if hasattr(hook_utils, name) else "MISSING")
                )
        except Exception as exc:
            self.logger.error("Could not inspect hook_utils: %r" % (exc,))

        try:
            from base_plugin import BasePlugin as _BasePlugin
            self.logger.info("BasePlugin import: OK")
            self.logger.info("BasePlugin methods: " + ", ".join(
                sorted(name for name in dir(_BasePlugin) if not name.startswith("_"))
            ))
        except Exception as exc:
            self.logger.error("Could not inspect BasePlugin: %r" % (exc,))

        self.logger.info(
            "Diagnostic build only: no method hooks are registered and no video behavior is changed."
        )

    def on_plugin_unload(self):
        self.logger.info("AyuGram Clean Seek diagnostics stopped")
