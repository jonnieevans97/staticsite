from textnode import *

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def to_html(self):
        raise NotImplementedError
    
    def props_to_html(self):
        return_str = ""
        if self.props == "" or self.props == None:
            return return_str
        else:
            for key in self.props:
                return_str += " "+key+"="+f'"{self.props[key]}"'
        return return_str
    
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value},children: {self.children}, {self.props})"
    
class LeafNode(HTMLNode):
    def __init__(self,tag,value,props=None):
        super().__init__(tag,value,None,props)
    
    def to_html(self):
        if self.value == None:
            raise ValueError("Leaf Nodes must have a value")
        elif self.tag == None:
            return str(self.value)
        else:
            return f'<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>'
    
    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.props})"
    
class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag,None, children, props)

    def to_html(self):
        if self.tag == None:
            raise ValueError("Parent Nodes must have a tag")
        if self.children == None:
            raise ValueError("Parent Nodes require children")
        else:
            child_tags = ""
            for child in self.children:
                child_tags += child.to_html()
            return f"<{self.tag}{self.props_to_html()}>{child_tags}</{self.tag}>"
        
def text_node_to_html_node(text_node):
    match text_node.text_type:
        case TextType.TEXT:
            return LeafNode(tag = None, value=text_node.text)
        case TextType.BOLD:
            return LeafNode(tag="b", value=text_node.text)
        case TextType.ITALIC:
            return LeafNode(tag="i", value=text_node.text)
        case TextType.CODE:
            return LeafNode(tag="code", value=text_node.text)
        case TextType.LINK:
            return LeafNode(tag="a",value=text_node.text,props={"href":text_node.url})
        case TextType.IMAGE:
            return LeafNode(tag="img",value="",props={"src":text_node.url,"alt":text_node.text})
        case _:
            raise Exception
        
