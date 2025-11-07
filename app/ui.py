# app/ui.py
import sys
import os
import streamlit as st
import uuid
import traceback
from PIL import Image

# --- Ensure project root is on sys.path ---
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# Try to import the processor
try:
    from app.video_processor import process_video
except Exception as e:
    st.error("Failed to import process_video from app.video_processor.")
    st.text("Full import error (traceback):")
    st.text(traceback.format_exc())
    st.stop()

st.title("Video Analyzer (YOLO + Tracking)")

uploaded_file = st.file_uploader("Upload a video", type=["mp4", "mov", "avi"])

if uploaded_file:
    input_dir = "videos"
    os.makedirs(input_dir, exist_ok=True)

    unique_name = f"{uuid.uuid4()}.mp4"
    input_path = os.path.join(input_dir, unique_name)

    with open(input_path, "wb") as f:
        f.write(uploaded_file.read())

    st.success("✅ Video uploaded")
    st.video(input_path)

    if st.button("Process Video"):
        with st.spinner("Processing... please wait"):
            try:
                result = process_video(input_path)
            except Exception as e:
                st.error("Error while processing video:")
                st.text(traceback.format_exc())
                st.stop()

        st.success("✅ Processing complete!")

        # Display summary
        st.subheader("Extracted Summary")
        st.json({
            "frames_processed": result["frames_processed"],
            "detections_found": result["detections_found"],
            "detections_sample": result["detections"]
        })

        # Display first few annotated frames
        st.subheader("Annotated Frames (sample)")
        annotated_dir = result["annotated_path"]
        if os.path.exists(annotated_dir):
            annotated_files = sorted(os.listdir(annotated_dir))[:5]  # show first 5
            for file_name in annotated_files:
                frame_path = os.path.join(annotated_dir, file_name)
                image = Image.open(frame_path)
                st.image(image, caption=file_name)
        else:
            st.warning(f"No annotated frames found at {annotated_dir}")
