import sys
import os
import pytest
from PyQt5.QtWidgets import QApplication, QLabel

# Ensure the script's directory is in the Python path
sys.path.append(os.path.abspath(os.path.dirname(__file__)))

# Import BlogLayout after modifying sys.path
from blog import BlogLayout

@pytest.fixture(scope="module")
def app():
    """Create a QApplication instance for testing."""
    return QApplication.instance() or QApplication([])

@pytest.fixture
def blog_window(app):
    """Create a BlogLayout instance for testing."""
    window = BlogLayout()
    return window

def test_window_initialization(blog_window):
    """Test if the BlogLayout window initializes correctly."""
    assert blog_window.windowTitle() == 'Simple Blog Layout'
    assert blog_window.width() == 500
    assert blog_window.height() == 300

def test_labels_exist(blog_window):
    """Test if all labels exist in the window."""
    labels = [child for child in blog_window.findChildren(QLabel)]
    assert len(labels) == 4  # 1 title + 3 paragraphs

    expected_texts = [
        "Welcome to My Blog!",
        "Lorem ipsum dolor sit amet",
        "Integer sit amet metus sem",
        "Praesent laoreet ex sed nunc"
    ]

    for label, expected_text in zip(labels, expected_texts):
        assert label.text().startswith(expected_text)  # Ensure content is correct

def test_labels_styles(blog_window):
    """Test if the title label has the correct style."""
    title_label = blog_window.findChildren(QLabel)[0]
    assert "font-size: 20px" in title_label.styleSheet()
    assert "font-weight: bold" in title_label.styleSheet()