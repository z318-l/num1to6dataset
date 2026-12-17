from ultralytics import YOLO
import os
import yaml

def predict_on_test():
    data_yaml = 'data.yaml'
    
    with open(data_yaml, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f)
    
    test_images_path = os.path.join(data['path'], data['val'])
    
    print(f"在测试集上运行预测...")
    print(f"测试图像路径: {test_images_path}")
    
    model = YOLO('runs/detect/num1to6/weights/best.pt')
    
    results = model.predict(
        source=test_images_path,
        imgsz=640,
        conf=0.25,
        save=True,
        save_txt=True,
        save_conf=True,
        project='runs/detect',
        name='predict',
        device='0'
    )
    
    print("\n预测完成!")
    print(f"结果保存在: runs/detect/predict/")
    
    return results

if __name__ == '__main__':
    predict_on_test()
