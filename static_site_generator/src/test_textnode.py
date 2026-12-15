import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD_TEXT)
        node2 = TextNode("This is a text node", TextType.BOLD_TEXT)
        self.assertEqual(node, node2)

    def test_not_equal(self):
        node = TextNode("I am a sex muffin", TextType.TEXT)
        node2 = TextNode("I am not a sex muffin", TextType.TEXT)
        self.assertNotEqual(node, node2)
    
    def test_url_isNone(self):
        node = TextNode("This is some kinda test", TextType.ITALIC_TEXT)
        self.assertIsNone(node.url)


if __name__ == "__main__":
    unittest.main()