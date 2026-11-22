from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QDialog, QErrorMessage, QHBoxLayout, QPushButton, QVBoxLayout, QWidget, QLabel, QLineEdit

def clear_layout(layout):
    for i in reversed(range(layout.count())): 
        layout.itemAt(i).widget().deleteLater()

class CalculatorWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.calc_layout = QVBoxLayout()
        self.calc_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        add_polygon_button = QPushButton("Napravi novi lik")
    
        add_polygon_button.clicked.connect(self.make_polygon)

        self.calc_layout.addWidget(add_polygon_button)

        self.setLayout(self.calc_layout)

    def make_polygon(self):
        polygon_entry_layout = QHBoxLayout()
        angle_count_input = QLineEdit(parent=self)
        
        def create_matrix_entry():
            # This part is a check for the angle count 
            angle_count = 0
            try: 
                angle_count = int(angle_count_input.text())
            except:
                err_dialog = QErrorMessage()
                err_dialog.showMessage("Broj kutova mora biti pozitivan cijeli broj.")
                err_dialog.exec()
                return
            clear_layout(polygon_entry_layout)
            
            # This is the actual construction of matrix inputs, 
            matrix_input_layout = QHBoxLayout()
            xy_layout = QVBoxLayout()
            
            xy_layout.addWidget(QLabel(" "))
            xy_layout.addWidget(QLabel("X"))
            xy_layout.addWidget(QLabel("Y"))
            matrix_input_layout.addLayout(xy_layout)
            for i in range(angle_count):
                dot_input_layout = QVBoxLayout() 
                dot_input_layout.addWidget(QLabel(f"T{i+1}"))
                x_input = QLineEdit()
                y_input = QLineEdit()

                dot_input_layout.addWidget(x_input)
                dot_input_layout.addWidget(y_input)

                matrix_input_layout.addLayout(dot_input_layout)
            self.calc_layout.addLayout(matrix_input_layout)

        submit_angle_button = QPushButton(text="Prihvati", parent=self)
        submit_angle_button.clicked.connect(create_matrix_entry)

        polygon_entry_layout.addWidget(QLabel("Upiši broj kutova lika: "))
        polygon_entry_layout.addWidget(angle_count_input)
        polygon_entry_layout.addWidget(submit_angle_button)

        self.calc_layout.addLayout(polygon_entry_layout)
