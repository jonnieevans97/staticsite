from enum import Enum
from htmlnode import *
from text_to_textnodes import text_to_textnodes
import os

def markdown_to_blocks(markdown):
    block_list = markdown.split("\n\n")
    stripped_blocks = []
    for block in block_list:
        strip_block = block.strip()
        if strip_block != "":
            stripped_blocks.append(strip_block)
    return stripped_blocks

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def block_to_block_type(text):
    lines = text.splitlines()
    if text == "":
        return BlockType.PARAGRAPH
    
    if lines[0].startswith("#") and len(lines) == 1:
        hash_count = 0
        correct_ch = False
        for ch in lines[0]:
            if ch == "#":
                hash_count += 1
            elif ch == " ":
                correct_ch = True
                break
            else:
                break
        if 1 <= hash_count <= 6 and correct_ch:
            return BlockType.HEADING
    if lines[0].startswith("```") and lines[-1].endswith("```") and len(lines) > 1:
        return BlockType.CODE
    valid_quote = True
    valid_unordered = True
    valid_ordered = True
    for line in lines:
        if not line.startswith(">"):
            valid_quote = False
            break
    if valid_quote:
        return BlockType.QUOTE
    for line in lines:
        if not line.startswith("- "):
            valid_unordered = False
            break
        
    if valid_unordered:    
        return BlockType.UNORDERED_LIST
    i = 1
    for line in lines:
        
        if not line.startswith(f"{i}. "):
            valid_ordered = False
            break
        i += 1
    if valid_ordered:
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    node_list = []
    for block in blocks:
        block_type = block_to_block_type(block)
        tag = None
        if block_type == BlockType.HEADING:
            hash_count = 0
            for ch in block:
                if ch == "#":
                    hash_count += 1
                if ch == " ":
                    break
            tag = f"h{hash_count}"
            text = block[hash_count + 1:]
            children = text_to_children(text)
            node = ParentNode(tag,children )
            node_list.append(node)
        if block_type == BlockType.PARAGRAPH:
            tag = "p"
            text = block.replace("\n", " ")
            children = text_to_children(text)
            node = ParentNode(tag,children )
            node_list.append(node)
        
        if block_type == BlockType.QUOTE:
            tag = "blockquote"
            lines = block.split("\n")
            new_lines = []
            for line in lines:
               new_lines.append(line.lstrip("> ")) 
            text = " ".join(new_lines)
            children = text_to_children(text)
            node = ParentNode(tag,children )
            node_list.append(node)
        
        if block_type == BlockType.UNORDERED_LIST:
            outertag = "ul"
            innertag = "li"
            children = []
            lines = block.split("\n")
            for line in lines:
                children.append(ParentNode(innertag,text_to_children(line[2:])))
            node = ParentNode(outertag,children)
            node_list.append(node)
        
        if block_type == BlockType.ORDERED_LIST:
            outertag = "ol"
            innertag = "li"
            children = []
            lines = block.split("\n")
            for line in lines:
                textline = line.split(". ", 1)
                children.append(ParentNode(innertag,text_to_children(textline[1])))
            node = ParentNode(outertag,children)
            node_list.append(node)
        if block_type == BlockType.CODE:
            text = block[4:-3]
        
            textnode = TextNode(text,TextType.TEXT)
            tempnode = text_node_to_html_node(textnode)
            tempnode2 = ParentNode("code", [tempnode])
            node = ParentNode("pre", [tempnode2])
            node_list.append(node)
    return ParentNode("div", node_list)

        
def text_to_children(text):
    textnodes = text_to_textnodes(text)
    htmlnodes = []
    for textnode in textnodes:
        htmlnodes.append(text_node_to_html_node(textnode))
    return htmlnodes

def extract_title(markdown):
    blocks = markdown_to_blocks(markdown)
    block_1 = blocks[0]
    if block_to_block_type(block_1) == BlockType.HEADING and block_1.startswith("# "):
        heading = block_1.split("#")[1].strip()
        return heading
    else:
        raise Exception("File lacks h1 header")

def generate_page(from_path, template_path, dest_path,basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    from_file = open(from_path, "r")
    md_file = from_file.read()
    from_file.close()

    temp_file = open(template_path, "r")
    template_file = temp_file.read()
    temp_file.close()

    node = markdown_to_html_node(md_file)
    html = node.to_html()

    title = extract_title(md_file)
    new_template = template_file.replace("{{ Title }}", title).replace("{{ Content }}", html)
    new_template = new_template.replace('href="/',f'href="{basepath}').replace('src="/', f'src={basepath}')
    dest_dir = os.path.dirname(dest_path)
    if dest_dir != "":
        os.makedirs(dest_dir, exist_ok=True)
    with open(dest_path, 'w') as d:
        d.write(new_template)

def generate_pages_recursively(dir_path_content, template_path, dest_dir_path,basepath):
    if os.path.isfile(dir_path_content):
        if dir_path_content.endswith(".md"):
            new_path = dir_path_content.replace(".md", ".html")
            generate_page(dir_path_content, template_path,os.path.join(dest_dir_path,new_path),basepath )
    else:
        list_dir = os.listdir(dir_path_content)
        for item in list_dir:
            if os.path.isfile(os.path.join(dir_path_content,item)):
                if item.endswith(".md"):
                    new_item = item.replace(".md", ".html")
                
                    generate_page(os.path.join(dir_path_content, item), template_path,os.path.join(dest_dir_path,new_item),basepath )
            else:
                generate_pages_recursively(os.path.join(dir_path_content,item), template_path, os.path.join(dest_dir_path,item),basepath)
    
    

