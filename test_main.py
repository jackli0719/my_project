import unittest
import sys
import os

# Add parent directory to path to import main
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import greet, add

class TestMainFunctions(unittest.TestCase):

    def test_greet(self):
        """Test the greet function."""
        # Capture stdout
        import io
        captured_output = io.StringIO()
        sys.stdout = captured_output

        greet("Alice")

        sys.stdout = sys.__stdout__
        self.assertIn("Hello, Alice", captured_output.getvalue())

    def test_add(self):
        """Test the add function."""
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(100, 200), 300)

if __name__ == '__main__':
    unittest.main()
