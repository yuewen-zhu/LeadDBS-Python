import unittest
from gui_demo_01 import build_window


class TestWindow(unittest.TestCase):
    def test_window(self):
        root = build_window()
        self.addCleanup(root.destroy)
        root.update_idletasks()
        self.assertEqual(root.title(), "Welcome to LEAD-DBS")
        self.assertEqual((root.winfo_width(), root.winfo_height()), (900, 620))
        self.assertEqual(root["bg"], "white")
        (label,) = root.winfo_children()
        self.assertEqual(label["text"], "Welcome to Lead-DBS")
        self.assertEqual((label["fg"], label["bg"]), ("#737373", "white"))
        self.assertEqual((label.winfo_x(), label.winfo_y()), (40, 30))
        self.assertEqual((label.winfo_width(), label.winfo_height()), (320, 30))
        label.place_configure(x=80)
        root.update_idletasks()
        self.assertEqual((label.winfo_x(), label.winfo_y()), (80, 30))


if __name__ == "__main__":
    unittest.main()
