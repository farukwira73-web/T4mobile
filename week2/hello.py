import sys
from PyQt5.QtWidgets import QApplication, QLabel, QWidget


def window():
    app = QApplication.instance() or QApplication(sys.argv)
    
    w = QWidget()
    w.setGeometry(100, 100, 500, 300)
    w.setWindowTitle('Hello PyQt5')

    label = QLabel(w)
    label.setText('Hello World!')
    label.setGeometry(50, 50, 100, 100)
    label.setToolTip('Tes Tooltips')

    w.show()
    return app, w


if __name__ == '__main__':
    app, window = window()
    sys.exit(app.exec_())