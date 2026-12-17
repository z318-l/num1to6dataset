# 训练和测试指南

## 环境配置

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 验证数据集
```bash
python validate_dataset.py
```

## 训练模型

### 3. 开始训练
```bash
python train.py
```

训练参数说明：
- `epochs=50`: 训练轮数（原脚本为 100；为控制训练时间调整为 50，报告中说明）
- `imgsz=640`: 图像大小
- `batch=16`: 批次大小
- `device='0'`: 使用第一块 GPU 训练（本机为 RTX 4060；如无 GPU 可改回 `'cpu'`）
- `workers=4`: Windows 下的 DataLoader 线程数

训练完成后，模型保存在 `runs/detect/num1to6/weights/best.pt`

## 测试模型

### 4. 运行测试
```bash
python test.py
```

测试结果包括：
- mAP50: 平均精度（IoU=0.5）
- mAP50-95: 平均精度（IoU=0.5-0.95）
- Precision: 精确率
- Recall: 召回率

### 5. 在测试集上预测
```bash
python predict.py
```

预测结果保存在 `runs/detect/predict/`，包括：
- 带标注的图像
- 预测的标签文件（.txt）
- 置信度信息

## 上传结果到GitHub

### 6. 提交训练和测试结果
```bash
git add runs/detect/num1to6/
git add runs/detect/predict/
git commit -m "Add training and testing results"
git push origin main
```

### 7. 更新README
在README.md中添加测试结果部分，包括：
- 训练曲线图
- 测试指标
- 预测结果示例
