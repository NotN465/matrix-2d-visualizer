import numpy as np
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QLineEdit, QWidget, QVBoxLayout, QHBoxLayout, QComboBox, QPushButton, QErrorMessage, QLabel

from matrix import rotate_around_point, translate_with_vector

def clear_layout(layout):
    for i in reversed(range(layout.count())): 
        layout.itemAt(i).widget().deleteLater()

class TransformationsWidget(QWidget):
    def __init__(self, plot, polygons, matrix_menus: list):
        super().__init__()

        # Plot is needed in order to represent polygons
        self.plot = plot
        self.polygons = polygons

        self.transformations_layout = QVBoxLayout()
        self.transformations_layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        
        # A drop down menu for selecting the operation done on matrices
        operation_layout = QHBoxLayout()

        self.menu_select_operation = QComboBox()
        self.menu_select_operation.addItems(["Translacija", "Rotacija"])
        self.menu_select_operation.currentTextChanged.connect(self.update_inputs)
        menu_submit_button = QPushButton("Izračunaj")
        menu_submit_button.clicked.connect(self.handle_transformation_operation)
        
        self.first_matrix_menu = matrix_menus[0] 
        self.second_matrix_menu = matrix_menus[1]
        self.third_matrix_menu = matrix_menus[2]
        
        # For the rotation opreation
        self.angle_input = QLineEdit()
        self.angle_input.setPlaceholderText("Kut rotiranja")
        self.angle_input.setVisible(False)
        
        # For the translation operation
        self.x_dot_input = QLineEdit()
        self.x_dot_input.setPlaceholderText("X koordinata")
        self.y_dot_input = QLineEdit()
        self.y_dot_input.setPlaceholderText("Y koordinata")


        operation_layout.addWidget(self.third_matrix_menu)
        operation_layout.addWidget(self.menu_select_operation)
        operation_layout.addWidget(self.angle_input)
        operation_layout.addWidget(self.x_dot_input)
        operation_layout.addWidget(self.y_dot_input)
        operation_layout.addWidget(menu_submit_button)

        self.transformations_layout.addLayout(operation_layout)

        self.setLayout(self.transformations_layout)
    def update_inputs(self):
        if self.menu_select_operation.currentText() == "Translacija":
            self.angle_input.setVisible(False)
        if self.menu_select_operation.currentText() == "Rotacija":
            self.angle_input.setVisible(True)

    def make_polygon_name(self, dots):
        polygon_name = f"{dots}dot {len(self.polygons.keys())}"
        i = 1
        while polygon_name in self.polygons.keys():
            polygon_name = f"{dots}dot {len(self.polygons.keys())+i}"
            i+=1
        return polygon_name
    def add_polygon(self, dots_x, dots_y):
        polygon = self.plot.plot(dots_x, dots_y, pen="b", symbol="o")
        
        polygon_name = self.make_polygon_name(len(dots_x)-1)
        self.polygons[polygon_name] = polygon
        # Add the polygon to the matrix operation menu
        
        # I need to add the polygon to both of them
        self.first_matrix_menu.addItem(polygon_name)
        self.third_matrix_menu.addItem(polygon_name)

        self.second_matrix_menu.addItem(polygon_name)

        print(self.polygons)

        return polygon
    def delete_polygon(self, polygon_to_delete, layout_to_delete):
        polygon_name_to_delete = ""
        for key, value in self.polygons.items():
            if value == polygon_to_delete:
                # Key in the dictionary is the name of the polygon
                polygon_name_to_delete = key
                del self.polygons[key]
                break
        
        # Remove item from combo boxes
        self.first_matrix_menu.removeItem(self.first_matrix_menu.findText(polygon_name_to_delete))
        self.second_matrix_menu.removeItem(self.second_matrix_menu.findText(polygon_name_to_delete))
        self.third_matrix_menu.removeItem(self.third_matrix_menu.findText(polygon_name_to_delete))

        self.plot.removeItem(polygon_to_delete)
        clear_layout(layout_to_delete)
        print(self.polygons)
    def make_gui_matrix_entry(self, angle_count, make_or_delete, polygon_plot):
        matrix_input_layout = QHBoxLayout()
        matrix_input_layout.addWidget(QLabel("Matrica"))
        delete_matrix_button = QPushButton("Izbriši")

        delete_matrix_button.clicked.connect(lambda: self.delete_polygon(polygon_plot, matrix_input_layout))
        matrix_input_layout.addWidget(delete_matrix_button)
        
        self.transformations_layout.addLayout(matrix_input_layout)

        return matrix_input_layout 

    def handle_transformation_operation(self):
        result_matrix: np.ndarray = None
        matrix1 = np.array(self.polygons[self.third_matrix_menu.currentText()].getData()) 
        try:
            angle = 0
            try:
                angle = int(self.angle_input.text())
            except:
                pass
            dot_x = int(self.x_dot_input.text())
            dot_y = int(self.y_dot_input.text())
            print(dot_x, dot_y, angle)

            if self.menu_select_operation.currentText() == "Translacija":
                result_matrix = translate_with_vector(matrix1, dot_x, dot_y) 
            if self.menu_select_operation.currentText() == "Rotacija":
                result_matrix = rotate_around_point(matrix1, angle, dot_x, dot_y)
            print(result_matrix)
        except Exception as exc:
            err_dialog = QErrorMessage()
            err_dialog.showMessage(f"Morate upisati X i Y koordinatu tocke: {exc}")
            err_dialog.exec()
            return
        new_polygon_plot = self.add_polygon(result_matrix[0], result_matrix[1])
        # Add the actual read only values to the GUI
        self.make_gui_matrix_entry(len(result_matrix[0])-1, False, new_polygon_plot)
        
