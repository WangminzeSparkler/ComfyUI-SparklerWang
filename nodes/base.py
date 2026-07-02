"""
基础节点类，所有节点继承此类，便于扩展
"""

import torch
import numpy as np
from PIL import Image
import folder_paths

class SparklerWangBaseNode:
    """所有SparklerWang节点的基类"""
    
    # 节点分类
    CATEGORY = "SparklerWang"
    
    # 输入输出类型定义
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {},
            "optional": {}
        }
    
    @classmethod
    def OUTPUT_TYPES(cls):
        return ()
    
    @classmethod
    def OUTPUT_IS_LIST(cls):
        return ()
    
    @classmethod
    def IS_CHANGED(cls):
        """用于检测输入是否变化"""
        return float("NaN")
    
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
    
    def pil_to_tensor(self, image):
        """PIL Image 转换为 ComfyUI tensor"""
        image = np.array(image).astype(np.float32) / 255.0
        if len(image.shape) == 2:
            image = np.stack([image, image, image], axis=2)
        return torch.from_numpy(image).unsqueeze(0)
    
    def tensor_to_pil(self, tensor):
        """ComfyUI tensor 转换为 PIL Image"""
        if tensor is None:
            return None
        i = 255.0 * tensor.cpu().numpy().squeeze(0)
        i = np.clip(i, 0, 255).astype(np.uint8)
        return Image.fromarray(i)
    
    def process_image_batch(self, images, process_func):
        """批量处理图像"""
        results = []
        for image in images:
            if isinstance(image, torch.Tensor):
                # 处理单张图像
                result = process_func(image)
                results.append(result)
            else:
                results.append(image)
        return results