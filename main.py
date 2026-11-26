import sys
import sqlite3
from PySide6.QtWidgets import QApplication, QMainWindow, QLabel, QFormLayout, QWidget, QLineEdit, QPushButton, QListWidget, QListWidgetItem
from PySide6.QtCore import Qt
from database import TodoDatabase

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("To-Do List")
        self.setGeometry(100, 100, 400, 500)

        self.db = TodoDatabase()

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        self.layout_form = QFormLayout()
        self.layout_form.setLabelAlignment(Qt.AlignLeft)
        central_widget.setLayout(self.layout_form)

        main_label = QLabel("<b>To-Do List</b>")
        self.layout_form.addWidget(main_label)
        main_label.setAlignment(Qt.AlignCenter)
        self.layout_form.addRow(main_label)

        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("New task...")
        self.layout_form.addRow("Task:", self.task_input)

        self.task_list = QListWidget()
        self.layout_form.addRow(self.task_list)

        self.add_button = QPushButton("Add Task")
        self.add_button.clicked.connect(self.create_rows_clicked)
        self.layout_form.addRow(self.add_button)
        self.add_button.clicked.connect(self.handle_add_task)

        self.delete_button = QPushButton("Delete Task")
        self.delete_button.clicked.connect(self.handle_delete_task)
        self.layout_form.addRow(self.delete_button)

        self.load_tasks()

    def create_rows(self, label_text, widget):
        self.layout_form.addRow(label_text, widget)

    def create_rows_clicked(self):
        self.row_count += 1
        self.create_rows(f"{self.row_count}:", QLineEdit())

    def handle_add_task(self):
        task_text = self.task_input.text().strip()
        if task_text:
            self.db.add_task(task_text)
            self.task_input.clear()
            self.load_tasks()

    def handle_delete_task(self):
        item = self.task_list.currentItem()
        if item is None:
            return
        task_id = item.data(Qt.UserRole)
        self.db.delete_task(task_id)
        self.load_tasks()

    def load_tasks(self):
        self.task_list.clear()
        for task in self.db.get_all_tasks():
            item = QListWidgetItem(task['task_name'])
            item.setData(Qt.UserRole, task['id'])
            self.task_list.addItem(item)

    def closeEvent(self, event):
        self.db.close()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())