import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QFormLayout, QWidget, QLineEdit, QPushButton
from PySide6.QtCore import Qt
from database import TodoDatabase

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("To-Do List")
        self.setGeometry(100, 100, 400, 500)


        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.layout = QFormLayout()
        self.layout.setLabelAlignment(Qt.AlignLeft)
        central_widget.setLayout(self.layout)

        main_label = QLabel("<b>To-Do List</b>")
        self.layout.addWidget(main_label)
        main_label.setAlignment(Qt.AlignCenter)

        self.row_count = 0
        self.create_rows(f"{self.row_count}:", QLineEdit())

        add_button = QPushButton("Adicionar Linha")
        add_button.clicked.connect(self.create_rows_clicked)
        self.layout.addWidget(add_button)
        self.add_button.clicked.connect(self.handle_add_task)

        self.load_tasks()

    def create_rows(self, label_text, widget):
        self.layout.addRow(label_text, widget)

    def create_rows_clicked(self):
        self.row_count += 1
        self.create_rows(f"{self.row_count}:", QLineEdit())

    def handle_add_task(self):
        task_text = self.task_input.text().strip()
        if task_text:
            self.db_add_task(task_text)
            self.task_input.clear()
            self.load_tasks()

    def load_tasks(self):
        self.task_list.clear()
        tasks = self.db.get_all_tasks()
        for task in tasks:
            self.task_list.addItem(task['task_name'])

    def closeEvent(self, event):
        self.db.close()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
