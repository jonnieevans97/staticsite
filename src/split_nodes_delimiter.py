from textnode import *
from extract_markdown_images import *

def split_nodes_delimiter(old_nodes, delimiter, text_type):
    split_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            split_list.append(node)
        else:
            temp_list = node.text.split(delimiter)
            if len(temp_list) % 2 == 0:
                raise Exception("Invalid Markdown syntax")
            else:
                for i in range(len(temp_list)):
                    if i % 2 == 0 and temp_list[i] != "":
                        split_list.append(TextNode(temp_list[i], TextType.TEXT))
                    elif i % 2 != 0 and temp_list[i] != "":
                        split_list.append(TextNode(temp_list[i], text_type))
                    else:
                        pass
    return split_list

def split_nodes_image(old_nodes):
    split_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            split_list.append(node)
            continue
        images = extract_markdown_images(node.text)
        if images == []:
            split_list.append(TextNode(node.text, TextType.TEXT))
        else:
            remaining_text = node.text
            for image in images:
                sections = remaining_text.split(f"![{image[0]}]({image[1]})",1)
                if sections[0] != "":
                    split_list.append(TextNode(sections[0], TextType.TEXT))
                split_list.append(TextNode(image[0], TextType.IMAGE, image[1]))
                remaining_text = sections[1]
            if remaining_text != "":
                split_list.append(TextNode(remaining_text, TextType.TEXT))


    return split_list

def split_nodes_link(old_nodes):
    split_list = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            split_list.append(node)
            continue
        links = extract_markdown_links(node.text)
        if links == []:
            split_list.append(TextNode(node.text, TextType.TEXT))
        else:
            remaining_text = node.text
            for link in links:
                sections = remaining_text.split(f"[{link[0]}]({link[1]})",1)
                if sections[0] != "":
                    split_list.append(TextNode(sections[0], TextType.TEXT))
                split_list.append(TextNode(link[0], TextType.LINK, link[1]))
                remaining_text = sections[1]
            if remaining_text != "":
                split_list.append(TextNode(remaining_text, TextType.TEXT))


    return split_list