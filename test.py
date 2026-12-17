from ultralytics import YOLO
import yaml

def test_model():
    data_yaml = 'data.yaml'
    
    print("开始测试模型...")
    
    model = YOLO('runs/detect/num1to6/weights/best.pt')
    
    results = model.val(
        data=data_yaml,
        imgsz=640,
        batch=16,
        device='0',
        split='val',
        project='runs/detect',
        name='val'
    )
    
    print("\n测试结果:")
    print(f"mAP50: {results.box.map50:.4f}")
    print(f"mAP50-95: {results.box.map:.4f}")
    print(f"精确率 (Precision): {results.box.mp:.4f}")
    print(f"召回率 (Recall): {results.box.mr:.4f}")
    
    print("\n测试完成!")
    print(f"结果保存在: runs/detect/val/")
    
    return results

if __name__ == '__main__':
    test_model()
