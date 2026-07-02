# ComfyUI-SparklerWang

ComfyUI的自定义节点集合，提供各种实用的图像处理功能。

## 功能列表

### 已实现节点

#### 1. 去除图片元数据 (ImageMetadataRemover)
移除图像的EXIF、ICC Profile、XMP等元数据信息。

**参数：**
- `image`: 输入图像
- `remove_exif`: 是否去除EXIF数据
- `remove_icc`: 是否去除ICC Profile
- `remove_xmp`: 是否去除XMP数据
- `remove_all`: 去除所有元数据

**输出：**
- 处理后的图像

## 安装

### 方法一：通过ComfyUI Manager
1. 在ComfyUI Manager中搜索 `ComfyUI-SparklerWang`
2. 点击安装

### 方法二：手动安装
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/yourusername/ComfyUI-SparklerWang
cd ComfyUI-SparklerWang
pip install -r requirements.txt