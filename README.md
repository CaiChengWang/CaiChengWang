# Caicheng Wang · 王才城

我研究如何用图神经网络预测金属管件弯曲后的形状。这里整理了两项相关研究的代码和数据，以及我为日常使用开发的 macOS 工具。

## 研究项目

**GN-TBS · 管件回弹预测**  
把管件网格表示为图，结合几何信息和成形工艺参数，预测弯曲卸载后的轴线回弹。仓库提供 PyTorch Geometric 实现，以及论文实验数据和结果的下载入口。  
[代码与实验资源](https://github.com/CaiChengWang/GN-TBS) · [论文 · Expert Systems with Applications](https://doi.org/10.1016/j.eswa.2024.124577)

**CFPT · 跨工艺管件轴线预测**  
这项研究关注模型能否利用一种弯曲工艺的数据，预测另一种工艺下的管件轴线。仓库提供绕弯和自由弯曲两组数据。每组包含工艺参数、弯曲前的节点坐标和对应的成形后坐标。  
[数据集与字段说明](https://github.com/CaiChengWang/Cross-forming-process-transfer-CFPT-)

## 个人工具

**Antigravity 网络启动器 · macOS**  
为 Google Antigravity 单独配置网络。启动前可以检测节点，工作中可以切换节点，公司内网继续使用系统路由。  
[源码与安装说明](https://github.com/CaiChengWang/antigravity-launcher)
