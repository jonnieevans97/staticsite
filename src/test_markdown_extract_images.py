from extract_markdown_images import *
import unittest

def test_extract_markdown_images(self):
    matches = extract_markdown_images(
        "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
    )
    self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

def test_extract_markdown_links(self):
    matches = extract_markdown_links(
        "This is text with a link [to youtube](https://www.youtube.com/@bootdotdev)"
    )
    self.asserListEqual([("to youtube", "https://www.youtube.com/@bootdotdev")], matches)

