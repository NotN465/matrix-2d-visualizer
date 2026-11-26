import numpy as np
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QComboBox, QDialog, QErrorMessage, QHBoxLayout, QPushButton, QVBoxLayout, QWidget, QLabel, QLineEdit
from matrix import add_sub_matrices

def clear_layout(layout):
    for i in reversed(range(layout.count())): 
        layout.itemAt(i).widget().deleteLater()

class CalculatorWidget(QWidget):
    def __init__(self, plot, polygons):
        super().__init__()
        
        # Plot is needed in order to represent polygons
        self.plot = plot
        self.polygons = polygons
        self.calc_layout = QVBoxLayout()
        self.calc_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        add_polygon_button = QPushButton("Napravi novi lik")
    
        add_polygon_button.clicked.connect(self.make_polygon)
        
        # A drop down menu for selecting the operation done on matrices
        operation_layout = QHBoxLayout()

        self.menu_select_operation = QComboBox()
        self.menu_select_operation.addItems(["Zbrajanje", "Oduzimanje"])
        menu_submit_button = QPushButton("Izračunaj")
        menu_submit_button.clicked.connect(self.handle_calc_operation)

        self.first_matrix_menu = QComboBox()
        self.second_matrix_menu = QComboBox()
        
        operation_layout.addWidget(self.first_matrix_menu)
        operation_layout.addWidget(self.second_matrix_menu)
        operation_layout.addWidget(self.menu_select_operation) 
        operation_layout.addWidget(menu_submit_button)

        self.calc_layout.addLayout(operation_layout)
        self.calc_layout.addWidget(add_polygon_button)

        self.setLayout(self.calc_layout)
    
    def handle_calc_operation(self):
        result_matrix: np.ndarray = None
        matrix1 = np.array(self.polygons[self.first_matrix_menu.currentText()].getData()) 
        matrix2 = np.array(self.polygons[self.second_matrix_menu.currentText()].getData()) 
        try: 
            if self.menu_select_operation.currentText() == "Zbrajanje":
                result_matrix = add_sub_matrices(matrix1, matrix2, True) 
            if self.menu_select_operation.currentText() == "Oduzimanje":
                result_matrix = add_sub_matrices(matrix1, matrix2, False)
        except:
            err_dialog = QErrorMessage()
            err_dialog.showMessage("Mogu se zbrajati samo likovi s istim brojem kutova.")
            err_dialog.exec()
            return
        self.add_polygon(result_matrix[0], result_matrix[1])
        
    def add_polygon(self, dots_x, dots_y):
            polygon = self.plot.plot(dots_x, dots_y, pen="b", symbol="o")
            
            polygon_name = f"{len(dots_x)-1}dot {len(self.polygons.keys())}" 
            self.polygons[polygon_name] = polygon
            # Add the polygon to the matrix operation menu
            
            self.first_matrix_menu.addItem(polygon_name)
            self.second_matrix_menu.addItem(polygon_name)
            print(self.polygons)
    def make_polygon(self):
        polygon_entry_layout = QHBoxLayout()
        angle_count_input = QLineEdit(parent=self)
        def get_and_set_polygon(matrix_input_layout):
            dots_x = [] 
            dots_y = []
            # get and set polygons
            for i in range(matrix_input_layout.count()):
                item = matrix_input_layout.itemAt(i)
                item_widget = item.widget()
                if item_widget is None:
                    item_widget = item.layout()
                # If it's a layout, then handle its elements as dots
                if isinstance(item_widget , QVBoxLayout):
                    x_y_index = 0
                    for j in range(item_widget.count()):
                        dot_widget = item_widget.itemAt(j).widget()
                        print(dot_widget, dot_widget.text())
                        if isinstance(dot_widget, QLineEdit):
                            if x_y_index == 0:
                                dots_x.append(int(dot_widget.text()))
                            if x_y_index == 1:
                                dots_y.append(int(dot_widget.text()))
                            x_y_index += 1
                        # reset counter 
                        if x_y_index == 2:
                            x_y_index = 0
            print(dots_x, dots_y)
            # This is done so that the polygon connects itself
            dots_x.append(dots_x[0])
            dots_y.append(dots_y[0])
            
            self.add_polygon(dots_x, dots_y)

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
            submit_matrix_input_button = QPushButton("Prihvati lik")
            submit_matrix_input_button.clicked.connect(lambda: get_and_set_polygon(matrix_input_layout))
            matrix_input_layout.addWidget(submit_matrix_input_button)

            self.calc_layout.addLayout(matrix_input_layout)
        
        submit_angle_button = QPushButton(text="Prihvati", parent=self)
        submit_angle_button.clicked.connect(create_matrix_entry)

        polygon_entry_layout.addWidget(QLabel("Upiši broj kutova lika: "))
        polygon_entry_layout.addWidget(angle_count_input)
        polygon_entry_layout.addWidget(submit_angle_button)

        self.calc_layout.addLayout(polygon_entry_layout)
