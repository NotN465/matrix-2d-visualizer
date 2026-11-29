import numpy as np
import pyqtgraph as pg
import sys
from PyQt6.QtCore import QSize, Qt
from PyQt6.QtWidgets import QApplication, QComboBox, QMainWindow, QWidget, QPushButton, QHBoxLayout, QVBoxLayout, QTabWidget, QLabel

sys.path.insert(0, 'gui')

from matrix import add_sub_matrices, multiply_matrices
from calculator import CalculatorWidget
from transformations import TransformationsWidget

"""
def matrix_input() -> np.ndarray:
    rows: int = 0
    columns: int = 0
    try:
        rows = int(input("Enter the number of rows for the matrix: ")) 
        columns = int(input("Enter the number of columns for the matrix:")) 
    except ValueError:
        print("You must enter a positive whole number")
    
    matrix: np.ndarray = np.zeros([rows, columns])
    for i in range(rows):
        j: int = 0
        while j < columns:
            try:
                matrix[i,j] = float(input(f"Enter the [{i},{j}] value: "))
                j += 1
            except ValueError:
                print("You can't enter a value that is not a float")
    return matrix


while True:
    matrix1: np.ndarray = matrix_input()
    matrix2: np.ndarray = matrix_input()
    print(matrix1, matrix2)

    print(multiply_matrices(matrix1, matrix2))
 
"""

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.resize(1100,700)

        widget = QWidget()
        tabs = QTabWidget()
        self.polygons = dict()
        
        self.plot = pg.PlotWidget()
        self.plot.showGrid(x=True, y=True, alpha=0.3)
        
        self.plot.setLabel("bottom", "X")
        self.plot.setLabel("left", "Y")

        self.plot.setXRange(-10,10)
        self.plot.setXRange(-10,10)

        self.plot.setAspectLocked(True)
        
        first_matrix_menu = QComboBox()
        second_matrix_menu = QComboBox()
        third_matrix_menu = QComboBox()

        calculator_tab = CalculatorWidget(self.plot, self.polygons, [first_matrix_menu, second_matrix_menu, third_matrix_menu])
        transformations_tab = TransformationsWidget(self.plot, self.polygons, [first_matrix_menu, second_matrix_menu, third_matrix_menu])

        self.setWindowTitle("2D objekti s matricama")
        
        tabs.addTab(calculator_tab, "Kalkulator")
        tabs.addTab(transformations_tab, "Transformacije")

        self.mainLayout = QHBoxLayout()
        self.mainLayout.addWidget(tabs)
        self.mainLayout.addWidget(self.plot)
        

        widget.setLayout(self.mainLayout)

        self.setCentralWidget(widget)
    

app = QApplication(sys.argv)
window = MainWindow()
window.show()

app.exec()
