from ultralytics import YOLO
import yaml

def train_model():
    data_yaml = 'data.yaml'
    
    print("开始训练模型...")
    
    model = YOLO('yolov8n.pt')
    
    results = model.train(
        data=data_yaml,
        epochs=50,       # 原脚本为 100；为控制训练时间调整为 50，报告中说明
        imgsz=640,
        batch=16,
        name='num1to6',
        project='runs/detect',
        device='0',      # 本机 RTX 4060；原脚本为 'cpu'
        workers=4        # Windows 下减少 DataLoader 线程，避免内存压力
    )
    
    print("训练完成!")
    print(f"模型保存在: runs/detect/num1to6/weights/")
    
    return results

if __name__ == '__main__':
    train_model()
