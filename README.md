# Airport Vision Project

## Project Structure

```
airport_vision_project/ 
 ├── configs/             # 配置文件目录 (存放摄像头流地址、模型阈值、天气判定参数等) 
 │   └── app_config.yaml  # 全局主配置文件 
 ├── data/                # 数据目录 (注意：实际开发中需将此目录加入 .gitignore) 
 │   ├── raw/             # 原始采集的视频/图像数据集 
 │   ├── processed/       # 预处理或增强后的中间数据 
 │   └── weights/         # 模型权重文件存放处 (如 yolov8n.pt, 转换后的 .trt 文件) 
 ├── notebooks/           # Jupyter Notebooks (用于早期的算法实验、数据探索和可视化打样) 
 ├── src/                 # 核心源代码目录 (系统的核心业务包) 
 │   ├── __init__.py 
 │   ├── ingestion/       # [接入层] 处理 RTSP 视频流拉取、抽帧逻辑 
 │   ├── enhancement/     # [增强层] 图像去雾、去雨、暗光增强算法 
 │   ├── detection/       # [检测层] SAHI 切片逻辑与 YOLO 模型推理 
 │   ├── tracking/        # [追踪层] DeepSORT/BoT-SORT 多目标时序追踪 
 │   └── utils/           # [工具类] 日志记录、OpenCV 画框渲染、坐标转换等 
 ├── main.py              # 项目主入口程序 (负责串联 src 下的各个模块，拉起 Pipeline) 
 ├── requirements.txt     # Python 依赖包清单 
 └── README.md            # 项目说明文档
```

## Description
This project aims to provide a comprehensive solution for airport vision tasks, including video ingestion, image enhancement, object detection, and tracking.

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Configure the application in `configs/app_config.yaml`.

3. Run the main application:
   ```bash
   python main.py
   ```
