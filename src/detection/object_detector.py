class ObjectDetector:
    def __init__(self, config):
        self.config = config
        self.model_path = config.get('model_path', 'yolov8n.pt')
        # Load YOLO model here
        print(f"ObjectDetector initialized with model: {self.model_path}")

    def detect(self, frame):
        # Run inference
        return []
