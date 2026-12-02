
from ultralytics import YOLO
from pathlib import Path
from yolo_mission_bridge import detections_to_events

# Load the trained VisDrone model
model = YOLO("best_model.pt")

# Path to one image on your computer
image_path = Path(
    r"C:\Users\Pbmis\Downloads\0000001_02999_d_0000005.jpg"
)

if not image_path.exists():

    print("Image not found. Check the image path.")

else:

    results = model.predict(
        source=str(image_path),
        conf=0.25,
        save=True
    )

    events = []

    for result in results:

        # Get original image dimensions
        image_height, image_width = result.orig_shape

        print(
            "\nOriginal image dimensions:",
            image_width,
            "x",
            image_height
        )

        for box in result.boxes:

            class_id = int(box.cls[0])
            confidence = float(box.conf[0])
            class_name = model.names[class_id]

            event = {
                "object": class_name,
                "confidence": round(confidence, 3),
                "bbox": [
                    round(float(value), 2)
                    for value in box.xyxy[0].tolist()
                ],
                "image_width": image_width,
                "image_height": image_height
            }

            events.append(event)

    print("\n--- YOLO DETECTION EVENTS ---")

    for event in events:
        print(event)

    print("\nTotal detections:", len(events))

    # Convert detections into simulated mission events
    mission_events = detections_to_events(events)

    print("\n--- GENERATED MISSION EVENTS ---")

    for mission_event in mission_events:
        print(mission_event)

    print("\nTotal mission events:", len(mission_events))
