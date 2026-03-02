class ImageEnhancer:
    def __init__(self, config):
        self.config = config
        self.enabled = config.get('enabled', False)
        print(f"ImageEnhancer initialized. Enabled: {self.enabled}")

    def process(self, frame):
        if not self.enabled:
            return frame
        # Apply enhancement logic here
        return frame
