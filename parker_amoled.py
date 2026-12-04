__id__ = "parker_amoled"
__name__ = "Parker AMOLED Black"
__description__ = "True AMOLED black theme for ExteraGram"
__author__ = "Parker"
__version__ = "1.0"
__min_version__ = "12.0.0"
__category__ = ["appearance"]

from base_plugin import BasePlugin, MethodHook
from android_utils import log

from org.telegram.ui.ActionBar import Theme
from org.telegram.messenger import NotificationCenter
from java.lang import Boolean


# Opaque pure black.
BLACK = -16777216

# Background colours only.
AMOLED_COLORS = [
    "key_dialogBackground",
    "key_windowBackgroundWhite",
    "key_windowBackgroundGray",
    "key_actionBarDefault",
    "key_actionBarDefaultArchived",
    "key_chats_menuBackground",
    "key_chat_messagePanelBackground",
    "key_chat_emojiPanelBackground",
]


class ThemeRefreshHook(MethodHook):

    def __init__(self, plugin):
        self.plugin = plugin

    def after_hooked_method(self, param):
        self.plugin.apply_amoled()


class Plugin(BasePlugin):

    def on_plugin_load(self):
        self._applying = False

        try:
            # Watch for normal theme refreshes.
            method = Theme.getClass().getDeclaredMethod(
                "refreshThemeColors",
                Boolean.TYPE,
                Boolean.TYPE
            )

            self.hook_method(method, ThemeRefreshHook(self))

            # Apply our palette immediately.
            self.apply_amoled()

            log("[Parker AMOLED] Plugin loaded successfully")

        except Exception as e:
            log("[Parker AMOLED] Loading error: " + str(e))

    def apply_amoled(self):

        if self._applying:
            return

        self._applying = True

        try:
            applied = 0

            for name in AMOLED_COLORS:

                try:
                    key = getattr(Theme, name)

                    Theme.setColor(key, BLACK, False)

                    applied += 1

                except Exception as e:
                    log("[Parker AMOLED] Could not apply "
                        + name + ": " + str(e))

            # Tell the interface to refresh.
            NotificationCenter.getGlobalInstance().postNotificationName(
                NotificationCenter.didSetNewTheme,
                False,
                False,
                True
            )

            log("[Parker AMOLED] Applied " + str(applied) + " colours")

        except Exception as e:
            log("[Parker AMOLED] Apply error: " + str(e))

        finally:
            self._applying = False
