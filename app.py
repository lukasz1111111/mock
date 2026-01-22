from flask import Flask, render_template_string, send_file, request, abort, redirect
import os
from datetime import datetime

app = Flask(__name__)

VIDEO_DIR = os.path.join(os.path.dirname(__file__), 'video')
VIDEO_EXTENSIONS = ['.mp4', '.webm', '.ogg', '.ogv']
MIME_TYPES = {
    '.mp4': 'video/mp4',
    '.webm': 'video/webm',
    '.ogg': 'video/ogg',
    '.ogv': 'video/ogg'
}

def get_video_files():
    """Get list of all video files in the video directory."""
    videos = []
    if not os.path.exists(VIDEO_DIR):
        return videos
    
    for filename in os.listdir(VIDEO_DIR):
        filepath = os.path.join(VIDEO_DIR, filename)
        if os.path.isfile(filepath):
            ext = os.path.splitext(filename)[1].lower()
            if ext in VIDEO_EXTENSIONS:
                stat = os.stat(filepath)
                size_mb = round(stat.st_size / (1024 * 1024), 2)
                mod_time = datetime.fromtimestamp(stat.st_mtime)
                videos.append({
                    'filename': filename,
                    'size_mb': size_mb,
                    'mod_time': mod_time.strftime('%Y-%m-%d %H:%M'),
                    'ext': ext
                })
    
    # Sort by modification time (newest first)
    videos.sort(key=lambda x: x['mod_time'], reverse=True)
    return videos

def is_safe_filename(filename):
    """Check if filename is safe (no path traversal)."""
    return os.path.basename(filename) == filename and '..' not in filename

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Video Gallery</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header p {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .content {
            display: flex;
            min-height: 600px;
        }
        
        .video-list {
            width: 350px;
            background: #f8f9fa;
            border-right: 1px solid #e0e0e0;
            overflow-y: auto;
            max-height: calc(100vh - 200px);
        }
        
        .video-list h2 {
            padding: 20px;
            background: #667eea;
            color: white;
            font-size: 1.2em;
            margin: 0;
            position: sticky;
            top: 0;
            z-index: 10;
        }
        
        .video-item {
            padding: 15px 20px;
            border-bottom: 1px solid #e0e0e0;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        
        .video-item:hover {
            background: #e8e9ea;
            transform: translateX(5px);
        }
        
        .video-item.active {
            background: #667eea;
            color: white;
        }
        
        .video-item.active:hover {
            background: #5568d3;
        }
        
        .video-name {
            font-weight: 600;
            margin-bottom: 5px;
            word-break: break-word;
        }
        
        .video-info {
            font-size: 0.85em;
            opacity: 0.7;
        }
        
        .video-item.active .video-info {
            opacity: 0.9;
        }
        
        .player-section {
            flex: 1;
            display: flex;
            flex-direction: column;
            background: #1a1a1a;
            padding: 30px;
        }
        
        .player-container {
            flex: 1;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }
        
        .video-player {
            width: 100%;
            max-width: 900px;
            background: #000;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
        }
        
        .video-info-panel {
            margin-top: 20px;
            background: rgba(255, 255, 255, 0.1);
            padding: 20px;
            border-radius: 10px;
            color: white;
            max-width: 900px;
            width: 100%;
        }
        
        .video-info-panel h3 {
            margin-bottom: 15px;
            font-size: 1.3em;
        }
        
        .info-row {
            display: flex;
            justify-content: space-between;
            padding: 8px 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .info-row:last-child {
            border-bottom: none;
        }
        
        .info-label {
            font-weight: 600;
            opacity: 0.8;
        }
        
        .empty-state {
            text-align: center;
            color: #999;
            padding: 60px 20px;
        }
        
        .empty-state h2 {
            font-size: 1.5em;
            margin-bottom: 10px;
        }
        
        .empty-state p {
            font-size: 1em;
        }
        
        @media (max-width: 768px) {
            .content {
                flex-direction: column;
            }
            
            .video-list {
                width: 100%;
                max-height: 300px;
            }
            
            .player-section {
                padding: 20px;
            }
            
            .header h1 {
                font-size: 1.8em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎬 Video Gallery</h1>
            <p>{{ video_count }} video{{ 's' if video_count != 1 else '' }} available</p>
        </div>
        
        <div class="content">
            <div class="video-list">
                <h2>📁 Videos</h2>
                {% if videos %}
                    {% for video in videos %}
                    <div class="video-item {{ 'active' if video.filename == current_video else '' }}" 
                         onclick="loadVideo('{{ video.filename }}')">
                        <div class="video-name">{{ video.filename }}</div>
                        <div class="video-info">
                            {{ video.size_mb }} MB • {{ video.mod_time }}
                        </div>
                    </div>
                    {% endfor %}
                {% else %}
                    <div class="empty-state">
                        <h2>No videos found</h2>
                        <p>Add video files to the <code>video/</code> folder</p>
                    </div>
                {% endif %}
            </div>
            
            <div class="player-section">
                {% if current_video %}
                <div class="player-container">
                    <video class="video-player" controls autoplay>
                        <source src="/video-file/{{ current_video }}" type="{{ current_mime }}">
                        Your browser does not support the video tag.
                    </video>
                    
                    <div class="video-info-panel">
                        <h3>📋 Video Information</h3>
                        <div class="info-row">
                            <span class="info-label">Filename:</span>
                            <span>{{ current_video }}</span>
                        </div>
                        <div class="info-row">
                            <span class="info-label">Size:</span>
                            <span>{{ current_size_mb }} MB</span>
                        </div>
                        <div class="info-row">
                            <span class="info-label">Modified:</span>
                            <span>{{ current_mod_time }}</span>
                        </div>
                        <div class="info-row">
                            <span class="info-label">Format:</span>
                            <span>{{ current_ext.upper() }}</span>
                        </div>
                    </div>
                </div>
                {% else %}
                <div class="empty-state" style="color: white;">
                    <h2>Select a video to play</h2>
                    <p>Choose a video from the list on the left</p>
                </div>
                {% endif %}
            </div>
        </div>
    </div>
    
    <script>
        function loadVideo(filename) {
            window.location.href = '/videos?video=' + encodeURIComponent(filename);
        }
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Redirect to videos page."""
    return redirect('/videos')

@app.route('/videos')
def videos_page():
    """Main page with video list and player."""
    videos = get_video_files()
    current_video = request.args.get('video', '')
    
    # Validate current video
    current_video_data = None
    if current_video:
        if not is_safe_filename(current_video):
            abort(400)
        current_video_data = next((v for v in videos if v['filename'] == current_video), None)
        if not current_video_data:
            current_video = ''
    
    # Prepare template variables
    template_vars = {
        'videos': videos,
        'video_count': len(videos),
        'current_video': current_video if current_video_data else '',
        'current_mime': MIME_TYPES.get(current_video_data['ext'], 'video/mp4') if current_video_data else '',
        'current_size_mb': current_video_data['size_mb'] if current_video_data else 0,
        'current_mod_time': current_video_data['mod_time'] if current_video_data else '',
        'current_ext': current_video_data['ext'] if current_video_data else ''
    }
    
    return render_template_string(HTML_TEMPLATE, **template_vars)

@app.route('/video-file/<filename>')
def video_file(filename):
    """Serve video files."""
    if not is_safe_filename(filename):
        abort(400)
    
    filepath = os.path.join(VIDEO_DIR, filename)
    
    if not os.path.exists(filepath) or not os.path.isfile(filepath):
        abort(404)
    
    ext = os.path.splitext(filename)[1].lower()
    if ext not in VIDEO_EXTENSIONS:
        abort(400)
    
    mime_type = MIME_TYPES.get(ext, 'video/mp4')
    
    return send_file(filepath, mimetype=mime_type)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
