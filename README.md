# Keyboard Switcher - Ulauncher Extension

Convert text between different keyboard layouts directly from Ulauncher. Perfect for when you accidentally type in the wrong keyboard layout!

![Keyboard Switcher Icon](images/icon.png)

## Features

- 🔄 Convert text between QWERTY and Hebrew keyboard layouts
- ⚡ Instant conversion as you type
- 📋 One-click copy to clipboard
- ⚙️ Configurable source and target layouts
- 🔀 Shows both conversion directions

## Installation

1. Open Ulauncher Preferences
2. Go to **Extensions** tab
3. Click **Add extension**
4. Paste: `https://github.com/davidelka/keyboard-switcher`

## Usage

1. Open Ulauncher
2. Type `kb ` followed by your text
3. Select the converted result to copy it to clipboard

### Example

If you typed "shalom" while your keyboard was set to Hebrew but you meant to type in English:
- Type `kb shalom` in Ulauncher
- Get the Hebrew equivalent: `דישךםצ`

## Configuration

Go to **Ulauncher Preferences → Extensions → Keyboard Switcher** to configure:

| Option | Description | Default |
|--------|-------------|---------|
| Keyword | The trigger keyword | `kb` |
| Source Layout | The keyboard layout you're typing with | `qwerty` |
| Target Layout | The keyboard layout to convert to | `hebrew` |
| Bidirectional Mode | Auto-detect each character's language and convert to opposite layout | `off` |

### Bidirectional Mode

When enabled, the extension will automatically detect each character:
- **Hebrew characters** → converted to QWERTY equivalent
- **English characters** → converted to Hebrew equivalent

This is useful when you have mixed text or when you're not sure which direction to convert.

## Supported Layouts

- **QWERTY** - Standard English keyboard
- **Hebrew** - Standard Israeli keyboard layout

## Adding New Layouts

To add a new keyboard layout, edit `keyboard_layouts.py`:

1. Create a new mapping dictionary (e.g., `QWERTY_TO_RUSSIAN`)
2. Add it to the `LAYOUTS` dictionary
3. Update `manifest.json` to include the new option in the preferences

## Contributing

Contributions are welcome! Feel free to:
- Add new keyboard layouts
- Improve the conversion logic
- Report bugs or suggest features

## License

MIT License
