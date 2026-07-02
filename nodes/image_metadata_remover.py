"""
去除图片元数据节点
移除EXIF、ICC Profile等元数据信息
"""

import io
from PIL import Image
import torch
import numpy as np
from .base import SparklerWangBaseNode

class ImageMetadataRemover(SparklerWangBaseNode):
    """
    去除图片元数据节点
    功能：移除图片的EXIF、ICC Profile、XMP等元数据信息
    """
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),  # ComfyUI标准图像输入
                "remove_exif": ("BOOLEAN", {
                    "default": True,
                    "label": "去除EXIF数据"
                }),
                "remove_icc": ("BOOLEAN", {
                    "default": True,
                    "label": "去除ICC Profile"
                }),
                "remove_xmp": ("BOOLEAN", {
                    "default": True,
                    "label": "去除XMP数据"
                }),
                "remove_all": ("BOOLEAN", {
                    "default": False,
                    "label": "去除所有元数据"
                })
            },
            "optional": {}
        }
    
    @classmethod
    def OUTPUT_TYPES(cls):
        return ("IMAGE",)
    
    @classmethod
    def OUTPUT_IS_LIST(cls):
        return (True,)  # 返回列表，支持批量处理
    
    def remove_metadata(self, image_tensor, remove_exif=True, remove_icc=True, 
                        remove_xmp=True, remove_all=False):
        """移除图像元数据"""
        # 转换为PIL Image
        pil_image = self.tensor_to_pil(image_tensor)
        if pil_image is None:
            return image_tensor
        
        # 如果选择去除所有元数据
        if remove_all:
            remove_exif = remove_icc = remove_xmp = True
        
        # 创建新图像（去除元数据）
        # 方法：创建新的空白图像，复制像素数据，不保留任何元数据
        new_image = Image.new(pil_image.mode, pil_image.size)
        new_image.putdata(pil_image.getdata())
        
        # 处理不同模式的图像
        if pil_image.mode == 'RGBA':
            # 保持透明通道
            new_image.putalpha(pil_image.split()[-1] if len(pil_image.split()) > 3 else None)
        
        # 转换为tensor返回
        return self.pil_to_tensor(new_image)
    
    def process(self, image, remove_exif=True, remove_icc=True, 
                remove_xmp=True, remove_all=False):
        """处理单张或批量图像"""
        # 检查输入是否为批量
        if isinstance(image, torch.Tensor):
            if len(image.shape) == 4:  # 批量图像 [batch, height, width, channels]
                results = []
                for i in range(image.shape[0]):
                    single_image = image[i:i+1]
                    result = self.remove_metadata(
                        single_image, remove_exif, remove_icc, remove_xmp, remove_all
                    )
                    results.append(result)
                # 合并批次
                if results:
                    return (torch.cat(results, dim=0),)
                return (image,)
            else:  # 单张图像
                result = self.remove_metadata(
                    image, remove_exif, remove_icc, remove_xmp, remove_all
                )
                return (result,)
        else:
            # 处理非tensor输入（兼容性处理）
            return (image,)
    
    def __call__(self, image, remove_exif=True, remove_icc=True, 
                 remove_xmp=True, remove_all=False):
        """节点执行函数"""
        return self.process(image, remove_exif, remove_icc, remove_xmp, remove_all)