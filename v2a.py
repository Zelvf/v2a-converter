import os
import sys
from moviepy.editor import VideoFileClip

# Supported video extensions for batch processing
VIDEO_EXTENSIONS = ('.mp4', '.mkv', '.avi', '.mov', '.flv', '.wmv', '.webm')

def convert_video_to_audio(input_file, output_ext="mp3"):
    """
    Converts a single video file to audio.
    """
    try:
        filename, _ = os.path.splitext(input_file)
        output_file = f"{filename}.{output_ext}"

        # Skip if audio already exists
        if os.path.exists(output_file):
            print(f"Skipping: {output_file} already exists.")
            return

        print(f"--- Processing: {os.path.basename(input_file)} ---")
        
        video_clip = VideoFileClip(input_file)
        if video_clip.audio is None:
            print(f"No audio track found in {input_file}")
            video_clip.close()
            return
            
        audio_clip = video_clip.audio
        audio_clip.write_audiofile(output_file, logger=None) # logger=None keeps the terminal clean
        
        audio_clip.close()
        video_clip.close()

    except Exception as e:
        print(f"Failed to convert {input_file}: {e}")

def batch_process(folder_path):
    """
    Finds all video files in a folder and converts them.
    """
    print(f"🚀 Scanning folder: {folder_path}")
    files = [f for f in os.listdir(folder_path) if f.lower().endswith(VIDEO_EXTENSIONS)]
    
    if not files:
        print("No video files found in this directory.")
        return

    print(f"Found {len(files)} videos. Starting batch conversion...\n")
    for file in files:
        full_path = os.path.join(folder_path, file)
        convert_video_to_audio(full_path)
    
    print("\n✅ Batch conversion complete.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Single file: python v2a.py path/to/video.mp4")
        print("  Batch folder: python v2a.py path/to/folder")
    else:
        target_path = sys.argv[1]

        if os.path.isdir(target_path):
            batch_process(target_path)
        elif os.path.isfile(target_path):
            convert_video_to_audio(target_path)
        else:
            print(f"Error: '{target_path}' is not a valid file or directory.")
