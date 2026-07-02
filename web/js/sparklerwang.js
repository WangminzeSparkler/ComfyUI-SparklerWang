/**
 * SparklerWang 前端扩展
 * 用于自定义UI和交互
 */

import { app } from "../../../scripts/app.js";
import { ComfyWidgets } from "../../../scripts/widgets.js";

// 注册自定义节点样式
app.registerExtension({
    name: "ComfyUI.SparklerWang",
    async beforeRegisterNodeDef(nodeType, nodeData, app) {
        // 为特定节点添加自定义UI
        if (nodeData.name === "ImageMetadataRemover") {
            // 添加自定义样式或功能
            console.log("ImageMetadataRemover node loaded");
        }
    },
    
    // 节点创建后的处理
    nodeCreated(node, app) {
        if (node.comfyClass === "ImageMetadataRemover") {
            // 可以添加额外的UI元素
        }
    }
});