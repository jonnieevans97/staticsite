import unittest
from markdown_to_blocks import *

class TestMarkdowntoBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )
    
    def test_markdown_to_blocks_not(self):
        md = """
This is a test block

this is a test block
"""
        blocks = markdown_to_blocks(md)
        self.assertNotEqual(blocks, 
                            [
                                "This is a test block this is a test block"],)
    
    def test_markdown_strip(self):
        md = """
  This is a test block

This is the next block
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(blocks,
                          [
                              "This is a test block", "This is the next block"
                          ])
    
    def test_block_to_block_paragraph(self):
        text = "This is a paragraph"
        self.assertEqual(block_to_block_type(text), BlockType.PARAGRAPH)
    
    def test_block_to_quote(self):
        text =">This is a quote\n>Still a quote"
        self.assertEqual(block_to_block_type(text), BlockType.QUOTE)
    
    def test_block_to_code(self):
        text="```\nThis is code\nThis is code\n```"
        self.assertEqual(block_to_block_type(text), BlockType.CODE)
    
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )
    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )
    
    def test_extract_title(self):
        md = "# This is the test header"
        actual = extract_title(md)
        self.assertEqual(actual, "This is the test header")
    
    def test_extract_whitespace(self):
        md = "#            This is the test header                    "
        actual = extract_title(md)
        self.assertEqual(actual, "This is the test header")