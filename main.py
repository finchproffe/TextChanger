from PySide6.QtWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import *
import re

STYLE_SHEET = """
QMainWindow {
    background-color: #2b2b2b;
}
QLabel {
    color: #ffffff;
    font-size: 12px;
    padding: 5px;
}
QTextEdit {
    background-color: #3b3b3b;
    color: #ffffff;
    border: 1px solid #555555;
    border-radius: 5px;
    padding: 5px;
    font-size: 13px;
}
QPushButton {
    background-color: #4a4a4a;
    color: #ffffff;
    border: none;
    border-radius: 5px;
    padding: 8px;
    margin: 2px;
}
QPushButton:hover {
    background-color: #666666;
}
QPushButton:pressed {
    background-color: #777777;
}
QTabWidget::pane {
    border: 1px solid #555555;
    border-radius: 5px;
    background-color: #2b2b2b;
}
QTabBar::tab {
    background-color: #3b3b3b;
    color: #ffffff;
    padding: 8px 15px;
    margin: 2px;
    border-radius: 3px;
}
QTabBar::tab:selected {
    background-color: #4a4a4a;
}
"""

class TextTransformer:
    def __init__(self, text):
        self.text = text

    def _get_unicode_fonts(self, text):
        fonts = {
            'mathematical_bold': str.maketrans(
                'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
                '𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐭𝐮𝐯𝐰𝐱𝐲𝐳'
            ),
            'mathematical_italic': str.maketrans(
                'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
                '𝐴𝐵𝐶𝐷𝐸𝐹𝐺𝐻𝐼𝐽𝐾𝐿𝑀𝑁𝑂𝑃𝑄𝑅𝑆𝑇𝑈𝑉𝑊𝑋𝑌𝑍𝑎𝑏𝑐𝑑𝑒𝑓𝑔ℎ𝑖𝑗𝑘𝑙𝑚𝑛𝑜𝑝𝑞𝑟𝑠𝑡𝑢𝑣𝑤𝑥𝑦𝑧'
            ),
            'medieval': str.maketrans(
                'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz',
                '𝔄𝔅ℭ𝔇𝔈𝔉𝔊ℌℑ𝔍𝔎𝔏𝔐𝔑𝔒𝔓𝔔ℜ𝔖𝔗𝔘𝔙𝔚𝔛𝔜ℨ𝔞𝔟𝔠𝔡𝔢𝔣𝔡𝔥𝔦𝔧𝔨𝔩𝔪𝔫𝔬𝔭𝔮𝔯𝔰𝔱𝔲𝔳𝔴𝔵𝔶𝔷'
            )
        }
        return [text.translate(font) for font in fonts.values()]

    def business_style(self):
        brackets = [
            ("【", "】"), ("❮", "❯"), ("‖", "‖"), ("《", "》"), ("⟦", "⟧"),
            ("⟨", "⟩"), ("『", "』"), ("«", "»"), ("〔", "〕"), ("⌈", "⌉"),
            ("⦗", "⦘"), ("〚", "〛"), ("⟪", "⟫"), ("⦅", "⦆"), ("⟬", "⟭"),
            ("〈", "〉"), ("⦑", "⦒"), ("⦓", "⦔"), ("⦕", "⦖"), ("⦗", "⦘")
        ]
        
        emojis = ["📊", "📈", "📑", "💼", "📋", "📱", "📌", "💡", "📎", "📥",
                  "💹", "📰", "📚", "📝", "💻", "📊", "📈", "📉", "📜", "💡"]
        
        variations = []
        for left, right in brackets:
            for emoji1 in emojis:
                for emoji2 in emojis:
                    if emoji1 != emoji2:
                        variations.append(f"{emoji1} {left}{self.text}{right} {emoji2}")
                        if len(variations) >= 100:
                            return variations
        return variations

    def happy_style(self):
        faces = [
            "(ﾉ◕ヮ◕)ﾉ*:･ﾟ✧", "૮₍ ˶ᵔ ᵕ ᵔ˶ ₎ა", "(◠‿◠✿)", "(◕‿◕✿)", 
            "♪(๑ᴖ◡ᴖ๑)♪", "୧(＾ 〰 ＾)୨", "(/◕ヮ◕)/", "(ﾉ´ヮ`)ﾉ*: ･ﾟ",
            "٩(◕‿◕｡)۶", "(◠﹏◠✿)", "◝(ᵔᵕᵔ)◜", "₍ᐢ⸝⸝› ̫ ‹⸝⸝ᐢ₎",
            "ʕ•ᴥ•ʔ", "(●´∀｀●)", "(*≧ω≦*)", "(◍•ᴗ•◍)", "♡(◡‿◡✿)"
        ]
        
        emojis = ["✨", "😄", "🎉", "⭐", "🌟", "🌈", "🎨", "🎪", "🌺", "🎵",
                  "🌸", "🎊", "🎯", "🎀", "💫", "🌟", "🦋", "🌺", "🍀", "🎈"]
        
        variations = []
        for face in faces:
            for emoji1 in emojis:
                for emoji2 in emojis:
                    if emoji1 != emoji2:
                        text = self.text.replace('!', '!!').replace('.', '!!!')
                        variations.append(f"{emoji1} {face} {text} {emoji2}")
                        if len(variations) >= 100:
                            return variations
        return variations

    def sad_style(self):
        faces = [
            "(╥﹏╥)", "( ͒˃̣̣̥᷄ᴗ˂̣̣̥᷅ ͒)", "(っ- ‸ – ς)", "( ╥ω╥ )", "( ˃̣̣̥⌓˂̣̣̥)", 
            "།︵།", "(´;ω;｀)", "(｡•́︿•̀｡)", "⊙︿⊙", "(◞‸◟；)", "=͟͟͞͞(꒪⌓꒪*)",
            "o(╥﹏╥)o", "(;´д｀)", "(๑◕︵◕๑)", "(っ˘̩╭╮˘̩)っ"
        ]
        emojis = ["😢", "😭", "😔", "💔", "🥀", "☔", "⛈️", "🌧️", "💧", "🕯️"]
        decorations = ["・゜", "｡･", "˚‧", "⋆｡", "﹒", "⊹", "୨୧", "︶︶"]
        
        variations = []
        text = self.text.replace('.', '...').lower()
        font_variations = self._get_unicode_fonts(text)
        
        for face in faces:
            for emoji1 in emojis:
                for emoji2 in emojis:
                    if emoji1 != emoji2:
                        for dec in decorations:
                            for font_text in [text] + font_variations:
                                variations.append(f"{dec}{emoji1} {face} {font_text} {emoji2}{dec}")
                                if len(variations) >= 100:
                                    return variations
        return variations

    def cute_style(self):
        faces = [
            "♡(◡‿◡✿)", "◝(⑅•ᴗ•⑅)◜", "♡(◕ᗜ◕✿)", "( ˘⌣˘)♡", "༼☯﹏☯༽",
            "(◕‿◕✿)", "♥╣[-_-]╠♥", "(◍•ᴗ•◍)", "ヾ(＾-＾)ノ", "(●´∀｀●)",
            "ʕ•ᴥ•ʔ", "(◠‿◠✿)", "♪(´▽｀)", "◟(◔ั₀◔ั)◞", "(｡♥‿♥｡)"
        ]
        emojis = ["🌸", "✿", "💕", "🎀", "💖", "🌺", "🌷", "💝", "🦋", "🌹"]
        decorations = ["♡", "❀", "✧", "✿", "◌", "❁", "❋", "✤", "✾"]
        
        variations = []
        cute_text = self.text.replace('r', 'w').replace('l', 'w')
        font_variations = self._get_unicode_fonts(cute_text)
        
        for face in faces:
            for emoji1 in emojis:
                for emoji2 in emojis:
                    if emoji1 != emoji2:
                        for dec in decorations:
                            for font_text in [cute_text] + font_variations:
                                variations.append(f"{dec}{emoji1} {face} {font_text} {emoji2}{dec}")
                                if len(variations) >= 100:
                                    return variations
        return variations

    def angry_style(self):
        return f"💢 {self.text.upper()} 💢" + " 😠"
    
    def fancy_style(self):
        return f"★·.·´¯`·.·★ {self.text} ★·.·´¯`·.·★"
    
    def gothic_style(self):
        return f"†† {self.text} ††".upper() + " 🦇"
    
    def magic_style(self):
        return f"∗✧{self.text}✧∗" + " 🔮✨"
    
    def tech_style(self):
        return f"</{self.text}>" + " 💻"
    
    def love_style(self):
        return f"♥°•.¸¸.•°♥ {self.text} ♥°•.¸¸.•°♥" + " 💝"
    
    def remove_punctuation(self):
        return re.sub(r'[^\w\s]', '', self.text)
    
    def uppercase(self):
        return self.text.upper()
    
    def lowercase(self):
        return self.text.lower()
    
    def capitalize_words(self):
        return ' '.join(word.capitalize() for word in self.text.split())
    
    def remove_spaces(self):
        return self.text.replace(' ', '')
    
    def add_dots(self):
        return '. '.join(word for word in self.text.split())
    
    def random_case(self):
        import random
        return ''.join(c.upper() if random.choice([True, False]) else c.lower() for c in self.text)
    
    def snake_case(self):
        return self.text.lower().replace(' ', '_')
    
    def camel_case(self):
        words = self.text.split()
        return words[0].lower() + ''.join(word.capitalize() for word in words[1:])

class TextTransformerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Text Transformer")
        self.setMinimumSize(800, 600)
        self.setStyleSheet(STYLE_SHEET)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setSpacing(10)
        layout.setContentsMargins(15, 15, 15, 15)
        
        input_group = QGroupBox()
        input_layout = QVBoxLayout(input_group)
        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText("Enter your text here...")
        input_layout.addWidget(self.input_text)
        
        tabs = QTabWidget()
        style_tab = QWidget()
        punct_tab = QWidget()
        tabs.addTab(style_tab, "✨ Styles")
        tabs.addTab(punct_tab, "🔤 Text")
        
        style_layout = QVBoxLayout(style_tab)
        style_buttons = QGridLayout()
        style_buttons.setSpacing(5)
        
        styles = [
            ("✨ Business", "business_style"),
            ("😊 Happy", "happy_style"),
            ("😢 Sad", "sad_style"),
            ("🌸 Cute", "cute_style"),
            ("😠 Angry", "angry_style"),
            ("✨ Fancy", "fancy_style"),
            ("🦇 Gothic", "gothic_style"),
            ("🔮 Magic", "magic_style"),
            ("💻 Tech", "tech_style"),
            ("💝 Love", "love_style"),
        ]
        
        self._create_button_grid(style_buttons, styles)
        style_layout.addLayout(style_buttons)
        
        punct_layout = QVBoxLayout(punct_tab)
        punct_buttons = QGridLayout()
        punct_buttons.setSpacing(5)
        
        punct_operations = [
            ("❌ No Punctuation", "remove_punctuation"),
            ("⬆️ UPPERCASE", "uppercase"),
            ("⬇️ lowercase", "lowercase"),
            ("📝 Capitalize", "capitalize_words"),
            ("⚡ No Spaces", "remove_spaces"),
            ("💫 Add Dots", "add_dots"),
            ("🔄 RaNdOm", "random_case"),
            ("🐍 snake_case", "snake_case"),
            ("🐪 camelCase", "camel_case"),
        ]
        
        self._create_button_grid(punct_buttons, punct_operations)
        punct_layout.addLayout(punct_buttons)
        
        output_group = QGroupBox()
        output_layout = QVBoxLayout(output_group)
        output_scroll = QScrollArea()
        output_scroll.setWidgetResizable(True)
        output_widget = QWidget()
        self.output_layout = QVBoxLayout(output_widget)
        output_scroll.setWidget(output_widget)
        output_layout.addWidget(output_scroll)
        
        layout.addWidget(input_group, stretch=1)
        layout.addWidget(tabs)
        layout.addWidget(output_scroll, stretch=2)

    def _create_button_grid(self, layout, items):
        for idx, (name, method) in enumerate(items):
            btn = QPushButton(name)
            btn.setMinimumWidth(120)
            btn.clicked.connect(lambda checked, m=method: self.transform_text(m))
            layout.addWidget(btn, idx // 3, idx % 3)
    
    def transform_text(self, method):
        text = self.input_text.toPlainText()
        transformer = TextTransformer(text)
        variations = getattr(transformer, method)()
        
        if not isinstance(variations, list):
            variations = [variations]
        
        for i in reversed(range(self.output_layout.count())): 
            widget = self.output_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)
        
        for idx, variation in enumerate(variations, 1):
            variation_layout = QHBoxLayout()
            
            number_label = QLabel(f"{idx}.")
            number_label.setFixedWidth(30)
            number_label.setStyleSheet("color: white; padding: 5px;")
            
            text_label = QLabel(variation)
            text_label.setWordWrap(True)
            text_label.setStyleSheet("color: white; padding: 5px;")
            
            copy_btn = QPushButton("📋")
            copy_btn.setFixedWidth(40)
            copy_btn.clicked.connect(lambda checked, text=variation: 
                QApplication.clipboard().setText(text))
            
            variation_layout.addWidget(number_label)
            variation_layout.addWidget(text_label, stretch=1)
            variation_layout.addWidget(copy_btn)
            
            container = QWidget()
            container.setLayout(variation_layout)
            self.output_layout.addWidget(container)
        
        self.output_layout.addStretch()

if __name__ == "__main__":
    app = QApplication([])
    app.setStyle('Fusion')
    window = TextTransformerApp()
    window.show()
    app.exec()
