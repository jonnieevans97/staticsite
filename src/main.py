from textnode import *
from split_nodes_delimiter import *
from markdown_to_blocks import *
import os
import shutil
import sys

dir_path_static = "./static"
dir_path_public = "./docs"
dir_path_content = "./content"
template_path = "./template.html"


def main():
    if len(sys.argv) == 1:
        basepath = "/"
    else:
        basepath = sys.argv[1]
    
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)
    source_to_destination(dir_path_static,dir_path_public)
    generate_pages_recursively(
        dir_path_content, 
        template_path, 
        dir_path_public,
        basepath,
        )

def source_to_destination(source, destination):
    dir_list = []
    if not os.path.exists(destination):
        os.mkdir(destination)
    dir_list = os.listdir(source)
    for dir in dir_list:
        source_path = os.path.join(source,dir)
        destination_path = os.path.join(destination, dir)
        if os.path.isfile(source_path):
            shutil.copy(source_path, destination_path)
        else:
            source_to_destination(source_path, destination_path)



    

main()