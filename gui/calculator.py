import numpy as np
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QComboBox, QDialog, QErrorMessage, QHBoxLayout, QPushButton, QVBoxLayout, QWidget, QLabel, QLineEdit
from matrix import add_sub_matrices, multiply_matrices

def clear_layout(layout):
    for i in reversed(range(layout.count())):
        
        if layout.itemAt(i).widget() != None:
            layout.itemAt(i).widget().deleteLater()
        else:
            # Meaning that it is a layout
            clear_layout(layout.itemAt(i))
            layout.removeItem(layout.itemAt(i))

class CalculatorWidget(QWidget):
    def __init__(self, plot, polygons, matrix_menus: list):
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
        self.menu_select_operation.addItems(["Zbrajanje", "Oduzimanje", "Množenje"])
        menu_submit_button = QPushButton("Izračunaj")
        menu_submit_button.clicked.connect(self.handle_calc_operation)

        self.first_matrix_menu = matrix_menus[0] 
        self.second_matrix_menu = matrix_menus[1]
        self.third_matrix_menu = matrix_menus[2]
        
        operation_layout.addWidget(self.first_matrix_menu)
        operation_layout.addWidget(self.second_matrix_menu)
        operation_layout.addWidget(self.menu_select_operation) 
        operation_layout.addWidget(menu_submit_button)

        self.calc_layout.addLayout(operation_layout)
        self.calc_layout.addWidget(add_polygon_button)

        self.setLayout(self.calc_layout)
    
    def make_gui_matrix_entry(self, angle_count, make_or_delete, polygon_plot):
        matrix_input_layout = QHBoxLayout()
        xy_layout = QVBoxLayout()
        
        xy_layout.addWidget(QLabel(" "))
        xy_layout.addWidget(QLabel("X"))
        xy_layout.addWidget(QLabel("Y"))
        matrix_input_layout.addLayout(xy_layout)
        polygon_matrix = np.array(polygon_plot.getData())

        for i in range(angle_count):
            dot_input_layout = QVBoxLayout() 
            dot_input_layout.addWidget(QLabel(f"T{i+1}"))
            x_input = QLineEdit()
            y_input = QLineEdit(str(polygon_matrix[1,i]))
            x_input.setReadOnly(True)
            y_input.setReadOnly(True)
            x_input.setText(str(polygon_matrix[0,i]))
            y_input.setText(str(polygon_matrix[1,i]))

            dot_input_layout.addWidget(x_input)
            dot_input_layout.addWidget(y_input)

            matrix_input_layout.addLayout(dot_input_layout)
        submit_matrix_input_button = QPushButton("Prihvati lik" if make_or_delete else "Izbriši")
        if make_or_delete:
            submit_matrix_input_button.clicked.connect(lambda: get_and_set_polygon(submit_matrix_input_button, matrix_input_layout))
        else:
            submit_matrix_input_button.clicked.connect(lambda: self.delete_matrix_entry(polygon_plot if not None else None, matrix_input_layout))
        matrix_input_layout.addWidget(submit_matrix_input_button)
        
        self.calc_layout.addLayout(matrix_input_layout)

        return matrix_input_layout

    def handle_calc_operation(self):
        result_matrix: np.ndarray = None
        matrix1 = np.array(self.polygons[self.first_matrix_menu.currentText()].getData()) 
        matrix2 = np.array(self.polygons[self.second_matrix_menu.currentText()].getData()) 
        try: 
            if self.menu_select_operation.currentText() == "Zbrajanje":
                result_matrix = add_sub_matrices(matrix1, matrix2, True) 
            if self.menu_select_operation.currentText() == "Oduzimanje":
                result_matrix = add_sub_matrices(matrix1, matrix2, False)
            if self.menu_select_operation.currentText() == "Množenje":
                matrix1 = np.delete(matrix1, -1, axis=1)
                matrix2 = np.delete(matrix2, -1, axis=1)
                result_matrix = multiply_matrices(matrix1, matrix2)

                result_matrix = np.column_stack((result_matrix, [result_matrix[0,0] , result_matrix[1,0] ] ))
        except Exception as exc:
            print(exc)
            err_dialog = QErrorMessage()
            err_dialog.showMessage(f"Something went wrong: {exc}")
            err_dialog.exec()
            return
        polygon_plot = self.add_polygon(result_matrix[0], result_matrix[1])
        # Add the actual read only values to the GUI
        self.make_gui_matrix_entry(len(result_matrix[0])-1, False, polygon_plot)
    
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

            #print(self.polygons)

            return polygon
    def delete_matrix_entry(self, polygon_to_delete, layout_to_delete):
        # Remove the item from the dictionary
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

        
        # remove item from the graph plot and clear the layout
        self.plot.removeItem(polygon_to_delete)
        clear_layout(layout_to_delete)
        #print(self.polygons)
    def make_polygon(self):
        polygon_entry_layout = QHBoxLayout()
        angle_count_input = QLineEdit(parent=self)
        def get_and_set_polygon(submit_button, matrix_input_layout):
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
                        #print(dot_widget, dot_widget.text())
                        if isinstance(dot_widget, QLineEdit):
                            if x_y_index == 0:
                                dots_x.append(int(dot_widget.text()))
                            if x_y_index == 1:
                                dots_y.append(int(dot_widget.text()))
                            x_y_index += 1
                            dot_widget.setReadOnly(True)
                        # reset counter 
                        if x_y_index == 2:
                            x_y_index = 0
            #print(dots_x, dots_y)
            # This is done so that the polygon connects itself
            dots_x.append(dots_x[0])
            dots_y.append(dots_y[0])
            
            # Change the button to make it a delete button
            submit_button.setText("Izbriši")
            submit_button.clicked.disconnect()

            polygon_plot = self.add_polygon(dots_x, dots_y)
            submit_button.clicked.connect(lambda: self.delete_matrix_entry(polygon_plot, matrix_input_layout))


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
            submit_matrix_input_button.clicked.connect(lambda: get_and_set_polygon(submit_matrix_input_button, matrix_input_layout))
            matrix_input_layout.addWidget(submit_matrix_input_button)

            self.calc_layout.addLayout(matrix_input_layout)
        
        submit_angle_button = QPushButton(text="Prihvati", parent=self)
        submit_angle_button.clicked.connect(create_matrix_entry)

        polygon_entry_layout.addWidget(QLabel("Upiši broj kutova lika: "))
        polygon_entry_layout.addWidget(angle_count_input)
        polygon_entry_layout.addWidget(submit_angle_button)

        self.calc_layout.addLayout(polygon_entry_layout)
