class VideoIngestor:
    def __init__(self, config):
        self.config = config
        self.source = config.get('rtsp_url', None)
        # Initialize video capture here (e.g., cv2.VideoCapture)
        print(f"VideoIngestor initialized with source: {self.source}")

    def get_frame(self):
        # Return next frame
        pass
