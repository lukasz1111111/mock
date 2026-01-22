# Video Gallery - Flask Application

A modern, responsive web application for browsing and playing video files, ready to deploy on Render.com.

## Features

- 🎬 Browse all video files from the `video/` folder
- ▶️ HTML5 video player with full controls
- 📱 Responsive design (mobile-friendly)
- 🎨 Modern gradient UI design
- 🔒 Secure file serving (path traversal protection)
- 📊 Video information display (size, date, format)
- ✅ Support for multiple formats: MP4, WebM, OGG, OGV

## Project Structure

```
video-gallery-app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── render.yaml           # Render.com configuration
├── .gitignore            # Git ignore rules
├── README.md             # This file
└── video/                # Video files directory
    └── .gitkeep          # Keeps folder in repository
```

## Local Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd video-gallery-app
   ```

2. **Create virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Add video files:**
   - Place your video files (MP4, WebM, OGG, OGV) in the `video/` folder
   - Example: `video/my-video.mp4`

5. **Run the application:**
   ```bash
   python app.py
   ```

6. **Open in browser:**
   - Navigate to `http://localhost:5000`
   - The app will redirect to `/videos`

## Deployment on Render.com

### Method 1: Using Render Dashboard

1. **Create a new Web Service:**
   - Go to [Render.com Dashboard](https://dashboard.render.com)
   - Click "New +" → "Web Service"

2. **Connect your repository:**
   - Connect your GitHub/GitLab account
   - Select this repository

3. **Configure the service:**
   - **Name:** `video-gallery` (or your preferred name)
   - **Environment:** `Python 3`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Python Version:** `3.11.0` (optional, set as environment variable)

4. **Deploy:**
   - Click "Create Web Service"
   - Render will automatically build and deploy your app

### Method 2: Using render.yaml (Recommended)

If you have `render.yaml` in your repository:

1. Go to Render Dashboard
2. Click "New +" → "Blueprint"
3. Connect your repository
4. Render will automatically detect `render.yaml` and configure the service

## Adding Video Files

### Option 1: Via Git (for small files)

1. Add video files to the `video/` folder:
   ```bash
   cp /path/to/your/video.mp4 video/
   ```

2. Commit and push:
   ```bash
   git add video/your-video.mp4
   git commit -m "Add video file"
   git push
   ```

3. Render will automatically redeploy

**Note:** Git repositories have size limits. For large files (>100MB), use Git LFS or external storage.

### Option 2: Via SSH (after deployment)

1. Get SSH access from Render dashboard
2. Connect via SSH:
   ```bash
   ssh <your-service>@<render-host>
   ```
3. Upload files to the `video/` directory

### Option 3: External Storage (Recommended for production)

For production with large files, consider:
- AWS S3
- Google Cloud Storage
- Cloudinary
- Render Disk (persistent storage)

Then modify `app.py` to serve files from external storage.

## Supported Video Formats

- **MP4** (`.mp4`) - Most common format
- **WebM** (`.webm`) - Open format, good for web
- **OGG** (`.ogg`) - Open format
- **OGV** (`.ogv`) - Ogg video format

## Security Features

- ✅ Path traversal protection (`..` blocked)
- ✅ Filename validation
- ✅ File existence checks
- ✅ MIME type validation
- ✅ Safe file serving

## Configuration

### Environment Variables

- `PORT` - Server port (automatically set by Render.com)
- `PYTHON_VERSION` - Python version (optional, default: 3.11.0)

### Customization

To customize the application:

1. **Change video directory:**
   ```python
   VIDEO_DIR = os.path.join(os.path.dirname(__file__), 'your-folder')
   ```

2. **Add more video formats:**
   ```python
   VIDEO_EXTENSIONS = ['.mp4', '.webm', '.ogg', '.ogv', '.avi', '.mov']
   ```

3. **Modify UI:** Edit the `HTML_TEMPLATE` in `app.py`

## Troubleshooting

### Videos not showing up?

1. Check that files are in the `video/` folder
2. Verify file extensions are supported (`.mp4`, `.webm`, `.ogg`, `.ogv`)
3. Check file permissions
4. Review application logs on Render.com

### Video won't play?

1. Check browser console for errors
2. Verify video file is not corrupted
3. Try a different video format (MP4 is most compatible)
4. Check MIME type in browser network tab

### Build fails on Render?

1. Check `requirements.txt` syntax
2. Verify Python version compatibility
3. Review build logs in Render dashboard
4. Ensure `gunicorn` is in requirements.txt

## Development

### Running in development mode:

```bash
export FLASK_ENV=development
python app.py
```

### Testing locally:

1. Add test video files to `video/` folder
2. Start the server
3. Navigate to `http://localhost:5000/videos`
4. Click on videos to test playback

## License

This project is open source and available for personal and commercial use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## Support

For issues related to:
- **Application:** Check the troubleshooting section above
- **Render.com:** Visit [Render.com Documentation](https://render.com/docs)
- **Flask:** Visit [Flask Documentation](https://flask.palletsprojects.com/)

---

**Made with ❤️ for easy video browsing**
