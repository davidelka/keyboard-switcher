"""
Keyboard layout mappings and converter class.
Add new keyboard layouts here by creating new mappings.
"""

# QWERTY to Hebrew keyboard mapping
# Based on standard Israeli keyboard layout
QWERTY_TO_HEBREW = {

    
    # Shifted characters
    'Q': '/',
    'W': "'",
    'E': 'ק',
    'R': 'ר',
    'T': 'א',
    'Y': 'ט',
    'U': 'ו',
    'I': 'ן',
    'O': 'ם',
    'P': 'פ',
    '{': '}',
    '}': '{',
    '|': '|',
    
    'A': 'ש',
    'S': 'ד',
    'D': 'ג',
    'F': 'כ',
    'G': 'ע',
    'H': 'י',
    'J': 'ח',
    'K': 'ל',
    'L': 'ך',
    ':': ':',
    '"': '"',
    
    'Z': 'ז',
    'X': 'ס',
    'C': 'ב',
    'V': 'ה',
    'B': 'נ',
    'N': 'מ',
    'M': 'צ',
    '<': '>',
    '>': '<',
    '?': '?',

        # Row 1 (number row - mostly same, but some have Hebrew)
    '`': ';',
    '~': '~',
    
    # Row 2 (QWERTY row)
    'q': '/',
    'w': "'",
    'e': 'ק',
    'r': 'ר',
    't': 'א',
    'y': 'ט',
    'u': 'ו',
    'i': 'ן',
    'o': 'ם',
    'p': 'פ',
    '[': ']',
    ']': '[',
    '\\': '\\',
    
    # Row 3 (ASDF row)
    'a': 'ש',
    's': 'ד',
    'd': 'ג',
    'f': 'כ',
    'g': 'ע',
    'h': 'י',
    'j': 'ח',
    'k': 'ל',
    'l': 'ך',
    ';': 'ף',
    "'": ',',
    
    # Row 4 (ZXCV row)
    'z': 'ז',
    'x': 'ס',
    'c': 'ב',
    'v': 'ה',
    'b': 'נ',
    'n': 'מ',
    'm': 'צ',
    ',': 'ת',
    '.': 'ץ',
    '/': '.',
}

# Create reverse mapping (Hebrew to QWERTY)
HEBREW_TO_QWERTY = {v: k for k, v in QWERTY_TO_HEBREW.items()}

# Define available layouts
LAYOUTS = {
    'qwerty': {
        'to_hebrew': QWERTY_TO_HEBREW,
    },
    'hebrew': {
        'to_qwerty': HEBREW_TO_QWERTY,
    }
}


class KeyboardLayoutConverter:
    """Converts text between different keyboard layouts"""
    
    def __init__(self):
        self.layouts = LAYOUTS
    
    def convert(self, text: str, source_layout: str, target_layout: str) -> str:
        """
        Convert text from source keyboard layout to target keyboard layout.
        
        Args:
            text: The text to convert
            source_layout: The source keyboard layout (e.g., 'qwerty', 'hebrew')
            target_layout: The target keyboard layout
            
        Returns:
            The converted text
        """
        if source_layout == target_layout:
            return text
        
        # Get the appropriate mapping
        mapping_key = f'to_{target_layout}'
        
        if source_layout not in self.layouts:
            raise ValueError(f"Unknown source layout: {source_layout}")
        
        if mapping_key not in self.layouts[source_layout]:
            # Try to get the reverse mapping
            reverse_mapping_key = f'to_{source_layout}'
            if target_layout in self.layouts and reverse_mapping_key in self.layouts[target_layout]:
                # Use the reverse of the target's mapping to source
                mapping = {v: k for k, v in self.layouts[target_layout][reverse_mapping_key].items()}
            else:
                raise ValueError(f"No mapping available from {source_layout} to {target_layout}")
        else:
            mapping = self.layouts[source_layout][mapping_key]
        
        # Convert each character
        result = []
        for char in text:
            if char in mapping:
                result.append(mapping[char])
            else:
                # Keep characters that don't have a mapping (numbers, spaces, etc.)
                result.append(char)
        
        return ''.join(result)
    
    def get_available_layouts(self) -> list:
        """Return list of available keyboard layouts"""
        return list(self.layouts.keys())
    
    def is_hebrew_char(self, char: str) -> bool:
        """Check if a character is Hebrew"""
        return '\u0590' <= char <= '\u05FF'
    
    def is_english_char(self, char: str) -> bool:
        """Check if a character is English letter"""
        return char.isalpha() and char.isascii()
    
    def bidirectional_convert(self, text: str) -> str:
        """
        Convert text bidirectionally - Hebrew chars to QWERTY, English chars to Hebrew.
        Each character is detected and converted to the opposite layout.
        
        Args:
            text: The text to convert
            
        Returns:
            The converted text with each character flipped to opposite layout
        """
        result = []
        
        for char in text:
            if self.is_hebrew_char(char):
                # Hebrew -> QWERTY
                if char in HEBREW_TO_QWERTY:
                    result.append(HEBREW_TO_QWERTY[char])
                else:
                    result.append(char)
            elif self.is_english_char(char) or char in QWERTY_TO_HEBREW:
                # English/QWERTY -> Hebrew
                if char in QWERTY_TO_HEBREW:
                    result.append(QWERTY_TO_HEBREW[char])
                else:
                    result.append(char)
            else:
                # Keep other characters (numbers, spaces, etc.)
                result.append(char)
        
        return ''.join(result)


# For easy testing
if __name__ == '__main__':
    converter = KeyboardLayoutConverter()
    
    # Test QWERTY to Hebrew
    test_qwerty = "shalom"
    converted = converter.convert(test_qwerty, 'qwerty', 'hebrew')
    print(f"QWERTY '{test_qwerty}' -> Hebrew: '{converted}'")
    
    # Test Hebrew to QWERTY
    test_hebrew = "שלום"
    converted = converter.convert(test_hebrew, 'hebrew', 'qwerty')
    print(f"Hebrew '{test_hebrew}' -> QWERTY: '{converted}'")
