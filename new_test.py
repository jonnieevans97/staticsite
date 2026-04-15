import sys
sys.path.insert(0, "src")
from htmlnode import LeafNode

node = LeafNode(tag="a", value="test", props={"href": "/contact"})
print(repr(node.props))
print(node.props_to_html())
print(node.to_html())
