import sys
import pytest
from PyQt5.QtWidgets import QApplication, QLabel, QWidget


def create_window():
    w = QWidget()
    w.setGeometry(100, 100, 500, 300)
    w.setWindowTitle('Hello PyQt5')

    label = QLabel(w)
    label.setText('Hello World!')
    label.setGeometry(50, 50, 100, 100)
    label.setToolTip('Tes Tooltips')

    return w, label


@pytest.fixture(scope="module")
def app():
    return QApplication.instance() or QApplication([])


@pytest.fixture
def hello_window(qtbot):
    window, label = create_window()
    qtbot.addWidget(window)
    window.show()
    return window, label


def test_window_initialization(hello_window):
    window, _ = hello_window
    assert window.windowTitle() == "Hello PyQt5"
    assert window.width() == 500
    assert window.height() == 300
    assert window.isVisible()


def test_label_properties(hello_window):
    _, label = hello_window
    assert label.text() == "Hello World!"
    assert label.toolTip() == "Tes Tooltips"
    assert label.x() == 50
    assert label.y() == 50