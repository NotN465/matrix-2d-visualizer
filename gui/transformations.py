from PyQt6.QtWidgets import QWidget

class TransformationsWidget(QWidget):
    def __init__(self, plot, polygons):
        super().__init__()

        # Plot is needed in order to represent polygons
        self.plot = plot
        self.polygons = polygons
