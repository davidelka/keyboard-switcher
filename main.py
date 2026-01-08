"""
Keyboard Switcher - Ulauncher Extension
Converts text between different keyboard layouts (QWERTY <-> Hebrew)
"""

from ulauncher.api.client.Extension import Extension
from ulauncher.api.client.EventListener import EventListener
from ulauncher.api.shared.event import KeywordQueryEvent, ItemEnterEvent
from ulauncher.api.shared.item.ExtensionResultItem import ExtensionResultItem
from ulauncher.api.shared.action.RenderResultListAction import RenderResultListAction
from ulauncher.api.shared.action.CopyToClipboardAction import CopyToClipboardAction
from ulauncher.api.shared.action.DoNothingAction import DoNothingAction

from keyboard_layouts import KeyboardLayoutConverter


class KeyboardSwitcherExtension(Extension):
    """Main extension class for keyboard layout switching"""

    def __init__(self):
        super().__init__()
        self.subscribe(KeywordQueryEvent, KeywordQueryEventListener())


class KeywordQueryEventListener(EventListener):
    """Handles keyword query events from Ulauncher"""

    def on_event(self, event, extension):
        query = event.get_argument()
        
        if not query:
            return RenderResultListAction([
                ExtensionResultItem(
                    icon='images/icon.png',
                    name='Type text to convert',
                    description='Enter text to convert between keyboard layouts',
                    on_enter=DoNothingAction()
                )
            ])

        # Get the source and target layouts from preferences
        source_layout = extension.preferences.get('source_layout', 'qwerty')
        target_layout = extension.preferences.get('target_layout', 'hebrew')
        bidirectional = extension.preferences.get('bidirectional', False)

        converter = KeyboardLayoutConverter()
        
        try:
            results = []
            
            if bidirectional:
                # Bidirectional mode: auto-detect each character's language
                converted_text = converter.bidirectional_convert(query)
                results.append(
                    ExtensionResultItem(
                        icon='images/icon.png',
                        name=converted_text,
                        description='Bidirectional: Each char converted to opposite layout. Click to copy',
                        on_enter=CopyToClipboardAction(converted_text)
                    )
                )
            else:
                # Standard mode: convert based on configured source/target
                converted_text = converter.convert(query, source_layout, target_layout)
                
                # Also show the reverse conversion
                reverse_converted = converter.convert(query, target_layout, source_layout)
                
                results.append(
                    ExtensionResultItem(
                        icon='images/icon.png',
                        name=converted_text,
                        description=f'{source_layout.upper()} → {target_layout.upper()}: Click to copy',
                        on_enter=CopyToClipboardAction(converted_text)
                    )
                )
                
                # Only add reverse if it's different from the direct conversion
                if reverse_converted != converted_text:
                    results.append(
                        ExtensionResultItem(
                            icon='images/icon.png',
                            name=reverse_converted,
                            description=f'{target_layout.upper()} → {source_layout.upper()}: Click to copy',
                            on_enter=CopyToClipboardAction(reverse_converted)
                        )
                    )
            
            return RenderResultListAction(results)
            
        except Exception as e:
            return RenderResultListAction([
                ExtensionResultItem(
                    icon='images/icon.png',
                    name='Error converting text',
                    description=str(e),
                    on_enter=DoNothingAction()
                )
            ])


if __name__ == '__main__':
    KeyboardSwitcherExtension().run()
