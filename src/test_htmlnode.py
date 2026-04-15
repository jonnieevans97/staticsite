import unittest

from htmlnode import *

class TestHTMLNode(unittest.TestCase):
    def test_html_eq(self):
        node = HTMLNode()
        node2 = HTMLNode()
        self.assertEqual(node.__repr__(), node2.__repr__())
    
    def test_html_not_eq(self):
        node = HTMLNode("?")
        node2 = HTMLNode(None,"TESTS")
        self.assertNotEqual(node.__repr__(), node2.__repr__())
    
    def test_children(self):
        node = HTMLNode(None,None,[HTMLNode()])
        node2 = HTMLNode(None,None,[HTMLNode(None)])
        self.assertEqual(node.__repr__(), node2.__repr__())
    
    def test_props_eq(self):
        node = HTMLNode(None,None,None, {"five":"ten"})
        node2 = HTMLNode(None,None,None, {"five":"ten"})
        self.assertEqual(node.__repr__(), node2.__repr__())
    
    def test_props_to_html(self):
        node = HTMLNode(None,None,None, {"five":"ten", "ten":"five"}).props_to_html()
        test_str = ' five="ten" ten="five"'
        self.assertEqual(node,test_str)
    
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
    
    def test_leaf_to_html_b(self):
        node = LeafNode("b", "Hello, world!")
        self.assertEqual(node.to_html(), "<b>Hello, world!</b>")
    
    def test_leaf_to_html_h1(self):
        node = LeafNode("h1", "Hello, world!")
        self.assertEqual(node.to_html(), "<h1>Hello, world!</h1>")
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
     )
        
    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
    


if __name__ == "__main__":
    unittest.main()