# ⚡ v2a-converter: High-Performance Video-to-Audio CLI

A lightweight, idempotent Python utility designed for efficient extraction of audio tracks from video containers. Built for speed, batch processing, and minimal resource overhead.

---

### 🔬 Technical Implementation
This tool leverages the `moviepy` engine to perform programmatic audio extraction. Key engineering features include:

*   **Idempotency:** The script automatically detects existing output files to prevent redundant processing cycles in batch environments.
*   **Memory Management:** Explicit stream closure on both video and audio clips to ensure stability during high-volume batch runs (e.g., 4K/UHD processing).
*   **Recursive-Ready Logic:** Designed to handle single-file targets or entire directory scans with automatic container detection.
*   **Silent Execution:** Optimized terminal output for professional log management.

### 🛠️ Core Engineering Stack
*   **Language:** Python 3.x
*   **Engine:** MoviePy (FFmpeg-backed)
*   **OS Support:** Cross-platform (Linux, Windows, macOS)

---

### 🚀 Usage

#### Prerequisites
```bash
pip install moviepy
```

#### Single File Extraction
Extracts the audio track and saves it as an `.mp3` in the same directory.
```bash
python v2a.py path/to/video.mp4
```

#### Batch Directory Processing
Scans the target directory for supported containers (`.mp4`, `.mkv`, `.avi`, etc.) and performs parallel-friendly sequential extraction.
```bash
python v2a.py path/to/folder
```

---

### 📂 Supported Containers
*   `.mp4`, `.mkv`, `.avi`, `.mov`, `.flv`, `.wmv`, `.webm`

---
<p align="center">
  <sub>Part of the <b>zelvf</b> Internal Tooling Library. 🔌</sub>
</p>
