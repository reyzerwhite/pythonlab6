from PyQt6.QtWidgets import(QMessageBox,QVBoxLayout,QHBoxLayout,QWidget,QMainWindow,QLabel,QLineEdit,QListWidget,QPushButton)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач")
        self.resize(500,400)
        self.init_ui()
        self.connect_signals()
        self.update_counter()
    def init_ui(self):
        central_Widget=QWidget()
        self.main_layout=QVBoxLayout(central_Widget)
        self.setCentralWidget(central_Widget)
        self.label=QLabel("Введите задачу",self)
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")
        self.add_button=QPushButton("Добавить",self)
        self.task_list = QListWidget(self)
        self.delete_button=QPushButton("Удалить",self)
        self.clear_button=QPushButton("Удалить все")
        self.counter_label=QLabel("количество задач",self)


        self.done_button=QPushButton("выполнено")
        self.counter_done=QLabel("выполнено задач: 0")
        self.main_layout.addWidget(self.done_button)
        self.main_layout.addWidget(self.counter_done)
        input_layout=QHBoxLayout()
        buttons_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        buttons_layout.addWidget(self.add_button)
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.clear_button)

        self.main_layout.addWidget(self.label)
        self.main_layout.addLayout(input_layout)
        self.main_layout.addWidget(self.task_list)
        self.main_layout.addLayout(buttons_layout)
        self.main_layout.addWidget(self.counter_label)
        self.main_layout.addWidget(self.done_button)
        self.main_layout.addWidget(self.counter_done)
    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)

        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button.clicked.connect(self.clear_task)
        self.done_button.clicked.connect(self.mark_done)
    def mark_done(self):
        row=self.task_list.currentRow()
        if row>=0:
            item=self.task_list.item(row)
            if not item.text().startswith("+"):
                item.setText("+" + item.text())
                self.update_counter()
            else:
                QMessageBox.warning(self,"ошибка","выберете задачу")
    def update_counter_done(self):
        total=self.task_list.count()
        done=0
        for i in range(total):
            item=self.task_list.item(i)
            if item.text().startswith("+"):
                done+=1
        self.counter_done.setText("выполненно задач:"+str(done))
        self.setWindowTitle("менеджер задач -" + str(total))
    
    def add_task(self):
        task =self.task_input.text().strip()
        if task=="":
            QMessageBox.warning(self,"ошибка","введите задачу")
        else:
            self.task_list.addItem(task)
            self.task_input.clear()
            self.update_counter()
    def delete_task(self):
        row=self.task_list.currentRow()
        if row ==-1:
            QMessageBox.warning(self,"ошибка","выберите задачу")
        else:
            answer=QMessageBox.question(self,"подтверждение","хотите удалить?",QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if answer== QMessageBox.StandardButton.Yes:
                self.task_list.takeItem(row)
                self.update_counter()
    def clear_task(self):
        if self.task_list.count()==0:
            QMessageBox.warning(self,"ошибка","список пуст")
        else:
            answer= QMessageBox.question(self,"подтвердите","хотите удалить все ?",QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
            if answer== QMessageBox.StandardButton.Yes:
                self.task_list.clear()
                self.update_counter()
    def update_counter(self):
        count=self.task_list.count()
        done=0
        for i in range(count):
            item=self.task_list.item(i)
            if item.text().startswith("+"):
                done+=1

        self.counter_label.setText(f"количество задач: {count}")
        self.counter_done.setText("выполнено задач:"+str(done))
        self.setWindowTitle("менеджер задач -" + str(count))
    








