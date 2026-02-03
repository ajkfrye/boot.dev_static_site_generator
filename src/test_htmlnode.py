import unittest

from htmlnode import HTMLNode


class TestHTMLNode(unittest.TestCase):
    # def test_eq(self):
    # node2 = HTMLNode("This is a text node", TextType.BOLD)
    # self.assertEqual(node, node2)

    def test_repr(self):
        node = HTMLNode("p", "rivitting paragraph")
        print(node)


if __name__ == "__main__":
    unittest.main()
