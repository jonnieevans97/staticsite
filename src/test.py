from htmlnode import LeafNode
node = LeafNode(tag="a", value="Contact me here", props={"href": "/contact"})
print(node.to_html())