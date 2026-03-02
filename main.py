import yaml
import sys
import os
from loguru import logger

# Add src to python path if needed, though structure usually handles it
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.ingestion import VideoIngestor
from src.enhancement import ImageEnhancer
from src.detection import ObjectDetector
from src.tracking import ObjectTracker
from src.utils import setup_logger

def load_config(config_path):
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def main():
    # Load configuration
    config_path = os.path.join("configs", "app_config.yaml")
    if not os.path.exists(config_path):
        logger.error(f"Config file not found: {config_path}")
        return

    config = load_config(config_path)
    
    # Setup logging
    setup_logger(config.get('logging', {}))
    logger.info("Starting Airport Vision Project...")

    # Initialize modules
    try:
        ingestor = VideoIngestor(config.get('ingestion', {}))
        enhancer = ImageEnhancer(config.get('enhancement', {}))
        detector = ObjectDetector(config.get('detection', {}))
        tracker = ObjectTracker(config.get('tracking', {}))
        
        logger.info("All modules initialized successfully.")
        
        # Main loop (simplified)
        # while True:
        #     frame = ingestor.get_frame()
        #     if frame is None: break
        #     enhanced_frame = enhancer.process(frame)
        #     detections = detector.detect(enhanced_frame)
        #     tracks = tracker.update(detections, enhanced_frame)
        #     ...

    except Exception as e:
        logger.exception(f"An error occurred during initialization or execution: {e}")

if __name__ == "__main__":
    main()
