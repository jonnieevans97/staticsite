from split_nodes_delimiter import *
from extract_markdown_images import *
def text_to_textnodes(text):
    text_node = [TextNode(text,TextType.TEXT )]
    text_node = split_nodes_delimiter(text_node, "**", TextType.BOLD)
    text_node = split_nodes_delimiter(text_node, "_", TextType.ITALIC)
    text_node = split_nodes_delimiter(text_node, "`", TextType.CODE)
    text_node = split_nodes_image(text_node)
    text_node = split_nodes_link(text_node)


    return text_node