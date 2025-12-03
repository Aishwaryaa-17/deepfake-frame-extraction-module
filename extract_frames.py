import cv2
import os
import csv
import shutil

# ------------------- CONFIGURATION -------------------
DATASET_DIR = "dataset"   # has 'real' and 'fake'
OUTPUT_DIR = "frames"     # output folder
LABEL_MAP = {"real": 0, "fake": 1}

VIDEO_EXTENSIONS = [".mp4", ".avi", ".mov", ".mkv"]
IMAGE_EXTENSIONS = [".jpg", ".jpeg", ".png"]

FRAME_STEP = 10  # extract every 10th frame from videos
# -----------------------------------------------------


def is_video(filename):
    return any(filename.lower().endswith(ext) for ext in VIDEO_EXTENSIONS)


def is_image(filename):
    return any(filename.lower().endswith(ext) for ext in IMAGE_EXTENSIONS)


def extract_frames_from_video(video_path, output_folder, label, writer):
    os.makedirs(output_folder, exist_ok=True)

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"❌ Could not open video: {video_path}")
        return

    frame_id = 0
    saved_id = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_id % FRAME_STEP == 0:
            frame_filename = f"frame_{saved_id:04d}.jpg"
            frame_path = os.path.join(output_folder, frame_filename)

            cv2.imwrite(frame_path, frame)

            writer.writerow([os.path.relpath(frame_path), label])
            saved_id += 1

        frame_id += 1

    cap.release()
    print(f"🎥 Extracted {saved_id} frames from video: {video_path}")


def copy_image_to_output(image_path, output_folder, label, writer):
    os.makedirs(output_folder, exist_ok=True)

    filename = os.path.basename(image_path)
    output_path = os.path.join(output_folder, filename)

    shutil.copy(image_path, output_path)

    writer.writerow([os.path.relpath(output_path), label])
    print(f"🖼 Copied image: {image_path}")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    labels_csv_path = os.path.join(OUTPUT_DIR, "labels.csv")
    csv_file = open(labels_csv_path, "w", newline="")
    writer = csv.writer(csv_file)
    writer.writerow(["frame_path", "label"])

    for category in ["real", "fake"]:
        category_dir = os.path.join(DATASET_DIR, category)
        label = LABEL_MAP[category]

        if not os.path.isdir(category_dir):
            continue

        for file in os.listdir(category_dir):
            file_path = os.path.join(category_dir, file)

            if is_video(file):
                video_name = os.path.splitext(file)[0]
                output_folder = os.path.join(OUTPUT_DIR, category, video_name)
                extract_frames_from_video(file_path, output_folder, label, writer)

            elif is_image(file):
                img_name = os.path.splitext(file)[0]
                output_folder = os.path.join(OUTPUT_DIR, category, img_name)
                copy_image_to_output(file_path, output_folder, label, writer)

    csv_file.close()
    print("\n✨ Processing completed!")
    print(f"✔ labels.csv created at: {labels_csv_path}")


if __name__ == "__main__":
    main()
