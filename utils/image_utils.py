"""
图像处理工具函数
"""

import io
import base64
from PIL import Image
import numpy as np
import torch

def pil_to_base64(pil_image, format='PNG'):
    """将PIL图像转换为Base64字符串"""
    buffer = io.BytesIO()
    pil_image.save(buffer, format=format)
    return base64.b64encode(buffer.getvalue()).decode('utf-8')

def base64_to_pil(base64_string):
    """将Base64字符串转换为PIL图像"""
    image_data = base64.b64decode(base64_string)
    buffer = io.BytesIO(image_data)
    return Image.open(buffer)

def get_image_info(pil_image):
    """获取图像基本信息"""
    return {
        'width': pil_image.width,
        'height': pil_image.height,
        'mode': pil_image.mode,
        'format': pil_image.format,
        'size': len(pil_image.tobytes())
    }

def has_metadata(pil_image):
    """检查图像是否包含元数据"""
    try:
        exif = pil_image._getexif()
        if exif is not None:
            return True
    except:
        pass
    
    # 检查其他元数据
    info = pil_image.info
    if info and any(key in info for key in ['exif', 'icc_profile', 'xmp', 'comment']):
        return True
    
    return False

def get_metadata_summary(pil_image):
    """获取元数据摘要"""
    summary = []
    
    # EXIF数据
    try:
        exif = pil_image._getexif()
        if exif:
            summary.append(f"EXIF标签数量: {len(exif)}")
    except:
        pass
    
    # ICC Profile
    if 'icc_profile' in pil_image.info:
        summary.append("包含ICC Profile")
    
    # XMP数据
    if 'xmp' in pil_image.info:
        summary.append("包含XMP数据")
    
    # 其他信息
    if 'comment' in pil_image.info:
        summary.append("包含注释信息")
    
    return summary if summary else ["无元数据"]