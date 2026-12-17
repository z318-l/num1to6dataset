# 数字 1~6 数据集

该数据集包含了数字 1 到 6 的在货架上图像数据，适用于图像分类任务。每个图像包括多个数字。

## 数据集结构
数据集目录结构如下：

```
dataset/
├── images
|   ├── train/
|   └── test/
└── labes/
    ├── train/
    └── test/
```
- `images/train/`：包含训练集图像。
- `images/test/`：包含测试集图像。
- `labels/train/`：包含训练集图像对应的标签文件。
- `labels/test/`：包含测试集图像对应的标签文件。

## 图像格式
图像文件采用常见的图像格式（JPEG），分辨率为 640x480 像素。

## 标签格式
标签文件为文本格式，每行包含图像中每个数字的类别和位置，格式如下：
```
<class_id> <x_center> <y_center> <width> <height>
```
- `<class_id>`：数字类别（0-5，分别代表 1-6）。
- `<x_center>`：边界框中心的 x 坐标（相对于图像宽度的比例）。
- `<y_center>`：边界框中心的 y 坐标（相对于图像高度的比例）。
- `<width>`：边界框的宽度（相对于图像宽度的比例）。
- `<height>`：边界框的高度（相对于图像高度的比例）。


## 使用说明

`data.yaml`: 数据配置文件

```yaml
path: ./dataset  # 数据集路径
train: images/train  # 训练集图像路径
val: images/test  # 测试集图像路径

nc: 6  # 类别数量
names: 
  0: huoxiang1
  1: huoxiang2
  2: huoxiang3
  3: huoxiang4
  4: huoxiang5
  5: huoxiang6
```
- `path`：数据集的根路径。
- `train`：训练集图像的相对路径。
- `val`：验证集图像的相对路径。
- `nc`：类别数量，这里为 6。
- `names`：类别名称映射，从 0 到 5 分别对应货箱 1 到 6。

## 训练和测试

### 快速开始

1. 安装依赖：
```bash
pip install -r requirements.txt
```

2. 验证数据集：
```bash
python validate_dataset.py
```

3. 训练模型：
```bash
python train.py
```

4. 测试模型：
```bash
python test.py
```

5. 在测试集上预测：
```bash
python predict.py
```

### 测试结果

训练和测试结果保存在以下目录：

- `runs/detect/num1to6/`: 训练结果
  - `weights/best.pt`: 最佳模型权重
  - `results.png`: 训练曲线
  - `confusion_matrix.png`: 混淆矩阵
  - `PR_curve.png`: 精确率-召回率曲线

- `runs/detect/predict/`: 预测结果
  - 带标注的预测图像
  - 预测标签文件（.txt）

详细说明请参考 [TRAINING_GUIDE.md](TRAINING_GUIDE.md)

## 本次训练与测试结果（2023116076）

- 运行环境：Windows 11、Python 3.10.14、PyTorch 2.2.2+cu121、ultralytics 8.3.202、NVIDIA RTX 4060 Laptop 8 GB。
- 数据集校验：`validate_dataset.py` 通过；训练/测试图片 4151/591，标签检查 4742/4742 有效，0 个问题。
- 训练：YOLOv8n（预训练 `yolov8n.pt`），50 epochs，imgsz=640，batch=16，device=0（GPU），workers=4；结果在 `runs/detect/num1to6/`。
- 测试指标（`test.py`）：Precision=0.8410，Recall=0.8412，mAP50=0.8087，mAP50-95=0.4453。
- 预测结果：`runs/detect/predict/` 共 591 张带检测框图片、591 个预测标签 txt。
- 调整说明：原 `train.py` 为 100 epochs、CPU；本次在 RTX 4060 上将 epochs 调整为 50、device 改为 `'0'`、workers 设为 4，其余参数（batch=16、imgsz=640、YOLOv8n 预训练）保持不变。
- 数据质量备注：原始数据集的 train:test 为 87.5%:12.5%（README 描述为 8:2），且测试图片与训练图片存在重复；本次未重新划分，测试指标应结合该问题理解。

![训练曲线](runs/detect/num1to6/results.png)

![混淆矩阵](runs/detect/num1to6/confusion_matrix.png)

![PR 曲线](runs/detect/num1to6/PR_curve.png)

![预测示例](runs/detect/predict/photo_20250716_154130_007.jpg)

本次训练过程、验证与测试截图保存在 `report-pics/`，详细过程见作业过程报告。

## 上传结果到GitHub

### 提交测试结果

```bash
git add runs/detect/num1to6/
git add runs/detect/predict/
git add requirements.txt
git add validate_dataset.py
git add train.py
git add test.py
git add predict.py
git add .gitignore
git add TRAINING_GUIDE.md
git commit -m "Add training scripts and test results"
git push origin main
```





