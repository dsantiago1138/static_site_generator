import unittest
from htmlnode import HTMLNode, LeafNode


class TestHTMLNode(unittest.TestCase):
    def test_node_output(self):
        node = HTMLNode(
            props={
                "href": "https://www.google.com",
                "target": "_blank",
            }
        )
        output =  ' href="https://www.google.com" target="_blank"'
        self.assertEqual(node.props_to_html(), output)
    
    def test_string_is_empty(self):
        node = HTMLNode()
        output = ""
        self.assertEqual(node.props_to_html(), output)
    
    def test_init(self):
        node = HTMLNode("p", "I eat tacos")
        self.assertEqual(node.props, None)
    
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Wide Open Beavers", {"href": "https://www.google.com",})
        self.assertEqual(node.to_html(),  '<a href="https://www.google.com">Wide Open Beavers</a>')
        
if __name__ == "__main__":
    unittest.main()

