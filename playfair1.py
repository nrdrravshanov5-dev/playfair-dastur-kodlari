import sys
import string
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class PlayfairCipher:
    def __init__(self, key):
        self.key = key.upper().replace("J", "I")
        self.matrix = self.generate_matrix()
        self.pairs = []
        self.text_matrix = []
    
    def generate_matrix(self):
        key_chars = []
        for char in self.key:
            if char not in key_chars and char in string.ascii_uppercase.replace("J", ""):
                key_chars.append(char)
        
        alphabet = string.ascii_uppercase.replace("J", "")
        for char in alphabet:
            if char not in key_chars:
                key_chars.append(char)
        
        matrix = []
        for i in range(0, 25, 5):
            matrix.append(key_chars[i:i+5])
        return matrix
    
    def find_position(self, char):
        for i in range(5):
            for j in range(5):
                if self.matrix[i][j] == char:
                    return i, j
        return None
    
    def prepare_text(self, text):
        text = text.upper().replace("J", "I")
        text = ''.join([c for c in text if c in string.ascii_uppercase.replace("J", "")])
        
        prepared = []
        i = 0
        while i < len(text):
            if i == len(text) - 1:
                prepared.append(text[i] + 'X')
                break
            
            if text[i] == text[i+1]:
                prepared.append(text[i] + 'X')
                i += 1
            else:
                prepared.append(text[i:i+2])
                i += 2
        
        self.pairs = prepared
        return prepared
    
    def create_text_matrix(self, text):
        text = text.upper().replace("J", "I")
        text = ''.join([c for c in text if c in string.ascii_uppercase.replace("J", "")])
        
        matrix = []
        chars = list(text[:25])
        
        while len(chars) < 25:
            chars.append('X')
        
        for i in range(0, 25, 5):
            matrix.append(chars[i:i+5])
        
        self.text_matrix = matrix
        return matrix
    
    def encrypt_pair(self, pair):
        a, b = pair[0], pair[1]
        row1, col1 = self.find_position(a)
        row2, col2 = self.find_position(b)
        
        if row1 == row2:
            return self.matrix[row1][(col1+1)%5] + self.matrix[row2][(col2+1)%5]
        elif col1 == col2:
            return self.matrix[(row1+1)%5][col1] + self.matrix[(row2+1)%5][col2]
        else:
            return self.matrix[row1][col2] + self.matrix[row2][col1]
    
    def decrypt_pair(self, pair):
        a, b = pair[0], pair[1]
        row1, col1 = self.find_position(a)
        row2, col2 = self.find_position(b)
        
        if row1 == row2:
            return self.matrix[row1][(col1-1)%5] + self.matrix[row2][(col2-1)%5]
        elif col1 == col2:
            return self.matrix[(row1-1)%5][col1] + self.matrix[(row2-1)%5][col2]
        else:
            return self.matrix[row1][col2] + self.matrix[row2][col1]
    
    def encrypt(self, text):
        pairs = self.prepare_text(text)
        result = ''
        for pair in pairs:
            result += self.encrypt_pair(pair)
        return result
    
    def decrypt(self, text):
        text = text.upper().replace("J", "I")
        pairs = [text[i:i+2] for i in range(0, len(text), 2)]
        result = ''
        for pair in pairs:
            result += self.decrypt_pair(pair)
        return result

class ModernPlayfairGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.cipher = None
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle("✨ Playfair Cipher - 5x5 Matritsa Tahlili")
        self.showMaximized()  # To'liq ekran rejimi
        
        # Markaziy widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Asosiy layout
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(15, 15, 15, 15)
        
        # Chap panel - Kirish qismi (30%)
        left_panel = self.create_left_panel()
        
        # O'ng panel - Matritsalar qismi (70%)
        right_panel = self.create_right_panel()
        
        main_layout.addWidget(left_panel, 30)
        main_layout.addWidget(right_panel, 70)
        
        self.apply_modern_style()
        
    def create_left_panel(self):
        panel = QFrame()
        panel.setObjectName("leftPanel")
        layout = QVBoxLayout(panel)
        layout.setSpacing(12)
        layout.setContentsMargins(15, 15, 15, 15)
        
        # Sarlavha
        title = QLabel("🔐 PLAYFAIR")
        title.setObjectName("mainTitle")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Kalit so'z kiritish
        key_frame = self.create_input_frame("KALIT SO'Z", "Kalit so'z...", False)
        self.key_input = key_frame.findChild(QLineEdit)
        layout.addWidget(key_frame)
        
        # Matn kiritish
        text_frame = self.create_input_frame("MATN", "Matn...", True)
        self.text_input = text_frame.findChild(QTextEdit)
        layout.addWidget(text_frame)
        
        # Tugmalar
        buttons_widget = self.create_buttons()
        layout.addWidget(buttons_widget)
        
        # Natija
        result_frame = self.create_input_frame("NATIJA", "Natija...", True, True)
        self.result_output = result_frame.findChild(QTextEdit)
        layout.addWidget(result_frame)
        
        # Tozalash
        self.clear_btn = QPushButton("🔄 TOZALASH")
        self.clear_btn.setObjectName("clearBtn")
        self.clear_btn.clicked.connect(self.clear_all)
        layout.addWidget(self.clear_btn)
        
        return panel
    
    def create_right_panel(self):
        panel = QFrame()
        panel.setObjectName("rightPanel")
        layout = QVBoxLayout(panel)
        layout.setSpacing(12)
        layout.setContentsMargins(15, 15, 15, 15)
        
        # Yuqori qism - 2 ta matritsa yonma-yon
        top_layout = QHBoxLayout()
        top_layout.setSpacing(12)
        
        # Kalit matritsasi
        key_widget = QWidget()
        key_layout = QVBoxLayout(key_widget)
        key_layout.setSpacing(5)
        key_layout.setContentsMargins(5, 5, 5, 5)
        
        key_title = QLabel("🔑 KALIT")
        key_title.setObjectName("smallTitle")
        key_title.setAlignment(Qt.AlignCenter)
        key_layout.addWidget(key_title)
        
        self.key_matrix_widget = self.create_matrix(40)  # 40px katak
        key_layout.addWidget(self.key_matrix_widget)
        
        # Matn matritsasi
        text_widget = QWidget()
        text_layout = QVBoxLayout(text_widget)
        text_layout.setSpacing(5)
        text_layout.setContentsMargins(5, 5, 5, 5)
        
        text_title = QLabel("📝 MATN")
        text_title.setObjectName("smallTitle")
        text_title.setAlignment(Qt.AlignCenter)
        text_layout.addWidget(text_title)
        
        self.text_matrix_widget = self.create_matrix(40)  # 40px katak
        text_layout.addWidget(self.text_matrix_widget)
        
        top_layout.addWidget(key_widget)
        top_layout.addWidget(text_widget)
        
        layout.addLayout(top_layout)
        
        # Pastki qism - Juftliklar va statistika
        bottom_layout = QVBoxLayout()
        bottom_layout.setSpacing(8)
        
        # Juftliklar matritsasi
        pairs_title = QLabel("📊 JUFTLIKLAR")
        pairs_title.setObjectName("smallTitle")
        pairs_title.setAlignment(Qt.AlignCenter)
        bottom_layout.addWidget(pairs_title)
        
        self.pairs_widget = self.create_pairs_matrix()
        bottom_layout.addWidget(self.pairs_widget)
        
        # Statistika
        self.stats_widget = self.create_stats_widget()
        bottom_layout.addWidget(self.stats_widget)
        
        layout.addLayout(bottom_layout)
        
        return panel
    
    def create_matrix(self, cell_size=40):
        widget = QWidget()
        layout = QGridLayout(widget)
        layout.setSpacing(4)
        layout.setContentsMargins(5, 5, 5, 5)
        
        cells = []
        for i in range(5):
            row_cells = []
            for j in range(5):
                cell = QLabel("?")
                cell.setObjectName("matrixCell")
                cell.setAlignment(Qt.AlignCenter)
                cell.setFixedSize(cell_size, cell_size)  # Rasm o'lchami
                cell.setStyleSheet(f"""
                    QLabel {{
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #667eea, stop:1 #5a67d8);
                        border-radius: {cell_size//5}px;
                        font-size: {cell_size//2}px;
                        font-weight: bold;
                        color: white;
                        border: 1px solid #c3dafe;
                    }}
                """)
                layout.addWidget(cell, i, j)
                row_cells.append(cell)
            cells.append(row_cells)
        
        if not hasattr(self, 'key_matrix_cells'):
            self.key_matrix_cells = cells
        else:
            self.text_matrix_cells = cells
        
        return widget
    
    def create_pairs_matrix(self):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setSpacing(8)
        layout.setContentsMargins(5, 5, 5, 5)
        
        # Juftliklar grid (3x5)
        grid_widget = QWidget()
        grid_layout = QGridLayout(grid_widget)
        grid_layout.setSpacing(4)
        
        self.pair_cells = []
        for i in range(3):  # 3 qator
            row_cells = []
            for j in range(5):  # 5 ustun
                pair_frame = QFrame()
                pair_frame.setObjectName("pairCell")
                pair_frame.setFixedSize(85, 35)
                pair_layout = QHBoxLayout(pair_frame)
                pair_layout.setSpacing(2)
                pair_layout.setContentsMargins(2, 2, 2, 2)
                
                char1 = QLabel("?")
                char1.setObjectName("pairChar")
                char1.setAlignment(Qt.AlignCenter)
                char1.setFixedSize(25, 25)
                
                arrow = QLabel("→")
                arrow.setObjectName("pairArrow")
                arrow.setAlignment(Qt.AlignCenter)
                arrow.setFixedSize(15, 25)
                
                char2 = QLabel("?")
                char2.setObjectName("pairChar")
                char2.setAlignment(Qt.AlignCenter)
                char2.setFixedSize(25, 25)
                
                pair_layout.addWidget(char1)
                pair_layout.addWidget(arrow)
                pair_layout.addWidget(char2)
                
                grid_layout.addWidget(pair_frame, i, j)
                row_cells.append((char1, char2))
            self.pair_cells.append(row_cells)
        
        layout.addWidget(grid_widget)
        
        # Qo'shimcha ma'lumot
        info_label = QLabel("Juftliklar")
        info_label.setObjectName("infoLabel")
        info_label.setAlignment(Qt.AlignCenter)
        info_label.setFixedWidth(80)
        layout.addWidget(info_label)
        
        return widget
    
    def create_stats_widget(self):
        widget = QFrame()
        widget.setObjectName("statsWidget")
        widget.setFixedHeight(60)
        layout = QHBoxLayout(widget)
        layout.setSpacing(8)
        layout.setContentsMargins(8, 5, 8, 5)
        
        self.stats_labels = {}
        stats_data = [
            ("Jami", "0"),
            ("Juft", "0"),
            ("X", "0"),
            ("Takror", "0")
        ]
        
        for title, value in stats_data:
            stat_widget = QFrame()
            stat_widget.setObjectName("statItem")
            stat_widget.setFixedWidth(70)
            stat_layout = QVBoxLayout(stat_widget)
            stat_layout.setSpacing(2)
            stat_layout.setContentsMargins(2, 2, 2, 2)
            
            title_label = QLabel(title)
            title_label.setObjectName("statTitle")
            title_label.setAlignment(Qt.AlignCenter)
            
            value_label = QLabel(value)
            value_label.setObjectName("statValue")
            value_label.setAlignment(Qt.AlignCenter)
            
            stat_layout.addWidget(title_label)
            stat_layout.addWidget(value_label)
            
            layout.addWidget(stat_widget)
            self.stats_labels[title] = value_label
        
        return widget
    
    def create_buttons(self):
        widget = QWidget()
        layout = QHBoxLayout(widget)
        layout.setSpacing(8)
        
        self.encrypt_btn = QPushButton("🔒 SHIFRLASH")
        self.encrypt_btn.setObjectName("actionBtn")
        self.encrypt_btn.clicked.connect(self.encrypt_text)
        
        self.decrypt_btn = QPushButton("🔓 DESHIFRLASH")
        self.decrypt_btn.setObjectName("actionBtn")
        self.decrypt_btn.clicked.connect(self.decrypt_text)
        
        layout.addWidget(self.encrypt_btn)
        layout.addWidget(self.decrypt_btn)
        
        return widget
    
    def create_input_frame(self, label_text, placeholder, is_multiline=False, is_result=False):
        frame = QFrame()
        frame.setObjectName("inputFrame")
        layout = QVBoxLayout(frame)
        layout.setSpacing(3)
        layout.setContentsMargins(8, 8, 8, 8)
        
        label = QLabel(label_text)
        label.setObjectName("inputLabel")
        layout.addWidget(label)
        
        if is_multiline:
            text_edit = QTextEdit()
            text_edit.setPlaceholderText(placeholder)
            text_edit.setMaximumHeight(80)
            if is_result:
                text_edit.setObjectName("resultBox")
                text_edit.setReadOnly(True)
            else:
                text_edit.setObjectName("textInput")
            layout.addWidget(text_edit)
        else:
            line_edit = QLineEdit()
            line_edit.setPlaceholderText(placeholder)
            line_edit.setObjectName("keyInput")
            line_edit.setMaximumHeight(35)
            layout.addWidget(line_edit)
        
        return frame
    
    def apply_modern_style(self):
        self.setStyleSheet("""
            QMainWindow {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #0f2027, stop:1 #2c5364);
            }
            
            #leftPanel, #rightPanel {
                background: rgba(255, 255, 255, 0.98);
                border-radius: 15px;
                border: 1px solid rgba(255, 255, 255, 0.3);
            }
            
            #mainTitle {
                font-size: 22px;
                font-weight: 800;
                padding: 10px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #667eea, stop:1 #764ba2);
                border-radius: 12px;
                color: white;
                max-height: 45px;
            }
            
            #smallTitle {
                font-size: 16px;
                font-weight: 700;
                padding: 5px;
                background: #edf2f7;
                border-radius: 8px;
                color: #2d3748;
                max-height: 30px;
            }
            
            #inputFrame {
                background: #f8faff;
                border-radius: 10px;
                border: 1px solid #e2e8f0;
            }
            
            #inputLabel {
                font-size: 12px;
                font-weight: 600;
                color: #4a5568;
            }
            
            QLineEdit, QTextEdit {
                background: white;
                border: 1px solid #cbd5e0;
                border-radius: 6px;
                padding: 5px 8px;
                font-size: 12px;
            }
            
            QLineEdit:focus, QTextEdit:focus {
                border: 2px solid #667eea;
            }
            
            #keyInput {
                font-size: 14px;
                font-weight: bold;
            }
            
            #resultBox {
                background: #f0f5ff;
                border: 2px solid #667eea;
                font-size: 13px;
            }
            
            #actionBtn, #clearBtn {
                font-size: 13px;
                font-weight: 700;
                padding: 8px;
                border-radius: 8px;
                border: none;
                color: white;
                min-height: 35px;
            }
            
            #actionBtn {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #48bb78, stop:1 #38a169);
            }
            
            #actionBtn:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #38a169, stop:1 #2f855a);
            }
            
            #clearBtn {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #718096, stop:1 #4a5568);
            }
            
            #clearBtn:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4a5568, stop:1 #2d3748);
            }
            
            #pairCell {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #f6ad55, stop:1 #ed8936);
                border-radius: 6px;
                border: 1px solid #fbd38d;
            }
            
            #pairChar {
                font-size: 14px;
                font-weight: 800;
                color: white;
                background: rgba(0, 0, 0, 0.2);
                border-radius: 4px;
            }
            
            #pairArrow {
                font-size: 12px;
                color: white;
            }
            
            #infoLabel {
                font-size: 12px;
                color: #4a5568;
                font-weight: 600;
            }
            
            #statsWidget {
                background: #2d3748;
                border-radius: 10px;
            }
            
            #statItem {
                background: rgba(255, 255, 255, 0.1);
                border-radius: 6px;
            }
            
            #statTitle {
                font-size: 10px;
                color: #a0aec0;
                font-weight: 600;
            }
            
            #statValue {
                font-size: 16px;
                font-weight: 900;
                color: #f6ad55;
            }
            
            QScrollBar:vertical {
                width: 8px;
                background: #edf2f7;
                border-radius: 4px;
            }
            
            QScrollBar::handle:vertical {
                background: #667eea;
                border-radius: 4px;
            }
        """)
    
    def update_all_matrices(self, text):
        if self.cipher:
            # Kalit matritsasi
            for i in range(5):
                for j in range(5):
                    self.key_matrix_cells[i][j].setText(self.cipher.matrix[i][j])
            
            # Matn matritsasi
            text_matrix = self.cipher.create_text_matrix(text)
            for i in range(5):
                for j in range(5):
                    self.text_matrix_cells[i][j].setText(text_matrix[i][j])
            
            # Juftliklar
            pairs = self.cipher.pairs
            for i in range(3):
                for j in range(5):
                    idx = i * 5 + j
                    if idx < len(pairs):
                        pair = pairs[idx]
                        char1, char2 = self.pair_cells[i][j]
                        char1.setText(pair[0])
                        char2.setText(pair[1])
                    else:
                        char1, char2 = self.pair_cells[i][j]
                        char1.setText("-")
                        char2.setText("-")
            
            # Statistika
            total = len(''.join(pairs))
            x_count = sum(1 for p in pairs if 'X' in p)
            repeat = sum(1 for i, p in enumerate(pairs) if i > 0 and p == pairs[i-1])
            
            self.stats_labels["Jami"].setText(str(total))
            self.stats_labels["Juft"].setText(str(len(pairs)))
            self.stats_labels["X"].setText(str(x_count))
            self.stats_labels["Takror"].setText(str(repeat))
    
    def encrypt_text(self):
        key = self.key_input.text().strip()
        text = self.text_input.toPlainText().strip()
        
        if not key or not text:
            QMessageBox.warning(self, "Diqqat", "Kalit va matnni kiriting!")
            return
        
        self.cipher = PlayfairCipher(key)
        encrypted = self.cipher.encrypt(text)
        self.result_output.setText(encrypted)
        self.update_all_matrices(text)
        
        QMessageBox.information(self, "Muvaffaqiyatli", "Matn shifrlandi!")
    
    def decrypt_text(self):
        key = self.key_input.text().strip()
        text = self.text_input.toPlainText().strip()
        
        if not key or not text:
            QMessageBox.warning(self, "Diqqat", "Kalit va matnni kiriting!")
            return
        
        self.cipher = PlayfairCipher(key)
        decrypted = self.cipher.decrypt(text)
        self.result_output.setText(decrypted)
        self.update_all_matrices(text)
        
        QMessageBox.information(self, "Muvaffaqiyatli", "Matn deshifrlandi!")
    
    def clear_all(self):
        self.key_input.clear()
        self.text_input.clear()
        self.result_output.clear()
        
        # Matritsalarni tozalash
        for i in range(5):
            for j in range(5):
                self.key_matrix_cells[i][j].setText("?")
                self.text_matrix_cells[i][j].setText("?")
        
        for i in range(3):
            for j in range(5):
                char1, char2 = self.pair_cells[i][j]
                char1.setText("?")
                char2.setText("?")
        
        for title in self.stats_labels:
            self.stats_labels[title].setText("0")
        
        self.cipher = None

def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    window = ModernPlayfairGUI()
    window.show()
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
