"""
ComfyUI-SparklerWang: 扩展ComfyUI功能的自定义节点集合
"""

import sys
import os

# 获取当前目录
NODE_DIR = os.path.dirname(os.path.abspath(__file__))

# 节点注册函数
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

def register_node(node_class, node_name=None):
    """注册节点到ComfyUI"""
    node_name = node_name or node_class.__name__
    NODE_CLASS_MAPPINGS[node_name] = node_class
    NODE_DISPLAY_NAME_MAPPINGS[node_name] = node_class.__name__.replace('_', ' ')

# 导入所有节点模块
from .nodes.image_metadata_remover import ImageMetadataRemover
from .nodes.base import SparklerWangBaseNode

# 注册节点
register_node(ImageMetadataRemover, "去除图片元数据")

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']