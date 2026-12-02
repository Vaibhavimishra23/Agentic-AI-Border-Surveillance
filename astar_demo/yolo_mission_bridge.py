
def detections_to_events(detections):
    """
    Convert YOLO detections into simulated mission events.
    Bounding-box centers are mapped to grid coordinates.
    This is a demonstration mapping, not real-world positioning.
    """

    events = []

    # Simulation grid dimensions
    grid_width = 30
    grid_height = 30

    for detection in detections:

        object_name = detection["object"]
        confidence = detection["confidence"]
        bbox = detection["bbox"]

        # Get original image dimensions dynamically
        image_width = detection["image_width"]
        image_height = detection["image_height"]

        if image_width <= 0 or image_height <= 0:
            continue

        # Confidence filtering
        if confidence < 0.40:
            continue

        # Object class filtering
        if object_name not in ["pedestrian", "people", "truck", "van"]:
            continue

        # Find the center of the detected object
        center_x = (bbox[0] + bbox[2]) / 2
        center_y = (bbox[1] + bbox[3]) / 2

        # Map original image coordinates to simulation grid
        grid_x = int(center_x / image_width * grid_width)
        grid_y = int(center_y / image_height * grid_height)

        # Keep targets inside the grid
        grid_x = max(0, min(grid_x, grid_width - 1))
        grid_y = max(0, min(grid_y, grid_height - 1))

        event = {
            "event": f"Investigate detected {object_name}",
            "target": (grid_x, grid_y),
            "priority": 3 if object_name in ["pedestrian", "people"] else 2,
            "object": object_name,
            "confidence": confidence
        }

        events.append(event)

    return events
