import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout

class BlogLayout(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setGeometry(100, 100, 500, 300)
        self.setWindowTitle('Simple Blog Layout')

        layout = QVBoxLayout()

        title = QLabel('Welcome to My Blog!')
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(title)

        para1 = QLabel('Lorem ipsum dolor sit amet, consectetur adipiscing elit.')
        para2 = QLabel('Integer sit amet metus sem, in dignissim ex.')
        para3 = QLabel('Praesent laoreet ex sed nunc, vehicula volutpat nulla.')

        layout.addWidget(para1)
        layout.addWidget(para2)
        layout.addWidget(para3)

        self.setLayout(layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BlogLayout()
    window.show()
    sys.exit(app.exec_())