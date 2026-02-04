#!/usr/bin/env python3
"""
Simple Audio Enhancement Server (No Flask Required)
Uses only Python standard library + our enhancement script
"""

import http.server
import socketserver
import cgi
import os
import sys
import tempfile
import urllib.parse
from pathlib import Path

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Load .env file if it exists
try:
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    if os.path.exists(env_path):
        with open(env_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip().strip('"').strip("'")
except Exception:
    pass  # .env file is optional

PORT = 5000

class AudioEnhancementHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            
            # Read and serve the HTML file
            html_path = os.path.join(os.path.dirname(__file__), 'templates', 'index.html')
            if os.path.exists(html_path):
                with open(html_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.wfile.write(b'<h1>HTML file not found</h1>')
        else:
            super().do_GET()
    
    def do_POST(self):
        if self.path == '/upload':
            try:
                # Parse multipart form data
                content_type = self.headers.get('Content-Type', '')
                if not content_type.startswith('multipart/form-data'):
                    import json
                    self.send_response(400)
                    self.send_header('Content-Type', 'application/json')
                    self.end_headers()
                    error_response = json.dumps({'error': 'Invalid content type'})
                    self.wfile.write(error_response.encode())
                    return
                
                # Get boundary
                boundary = content_type.split('boundary=')[1].encode()
                
                # Read the request body
                content_length = int(self.headers.get('Content-Length', 0))
                post_data = self.rfile.read(content_length)
                
                # Parse multipart data
                parts = post_data.split(b'--' + boundary)
                
                file_data = None
                filename = None
                
                for part in parts:
                    if b'Content-Disposition: form-data' in part:
                        # Extract filename
                        if b'filename=' in part:
                            header, body = part.split(b'\r\n\r\n', 1)
                            filename_match = [line for line in header.split(b'\r\n') if b'filename=' in line]
                            if filename_match:
                                filename = filename_match[0].split(b'filename=')[1].strip(b'"').decode('utf-8')
                                file_data = body.rstrip(b'\r\n--')
                
                if not file_data or not filename:
                    import json
                    self.send_response(400)
                    self.send_header('Content-Type', 'application/json')
                    self.end_headers()
                    error_response = json.dumps({'error': 'No file uploaded'})
                    self.wfile.write(error_response.encode())
                    return
                
                # Save uploaded file temporarily
                temp_dir = tempfile.mkdtemp()
                input_path = os.path.join(temp_dir, filename)
                
                with open(input_path, 'wb') as f:
                    f.write(file_data)
                
                # Import and run enhancement
                try:
                    # Try professional enhancement first (best quality - like Adobe Voice Enhancer)
                    try:
                        from enhance_openai import enhance_audio_professional
                        # Check for OpenAI API key
                        openai_key = os.getenv('OPENAI_API_KEY')
                        use_openai = openai_key is not None
                        enhance_func = lambda inp, out: enhance_audio_professional(
                            inp, out, noise_reduction=0.7, 
                            openai_key=openai_key, use_openai=use_openai
                        )
                        if use_openai:
                            print("   Using professional enhancement with OpenAI API...")
                        else:
                            print("   Using professional-grade enhancement (set OPENAI_API_KEY for API features)...")
                    except ImportError:
                        # Fallback to advanced enhancement
                        try:
                            from enhance_advanced import enhance_audio_advanced
                            enhance_func = lambda inp, out: enhance_audio_advanced(inp, out, noise_reduction=0.6, voice_boost=True)
                            print("   Using advanced audio enhancement (voice boost + noise reduction)...")
                        except ImportError:
                            # Fallback to proper enhancement
                            try:
                                from enhance_proper import enhance_audio_ffmpeg
                                enhance_func = lambda inp, out: enhance_audio_ffmpeg(inp, out, noise_reduction=0.3, remove_breathing=True)
                                print("   Using professional ffmpeg enhancement...")
                            except ImportError:
                                # Fallback to simple version
                                try:
                                    from enhance_simple import enhance_audio_simple
                                    enhance_func = enhance_audio_simple
                                    print("   Using simple enhancement (install ffmpeg for better results)...")
                                except ImportError:
                                    # Last resort: full version
                                    from enhance_audio import enhance_audio_local
                                    enhance_func = lambda inp, out: enhance_audio_local(inp, out, aggressive=True)
                                    print("   Using basic enhancement...")
                    
                    # Generate output filename
                    file_ext = Path(filename).suffix
                    output_filename = f"{Path(filename).stem}_enhanced{file_ext}"
                    output_path = os.path.join(temp_dir, output_filename)
                    
                    # Enhance audio
                    enhanced_path = enhance_func(input_path, output_path)
                    
                    # Check if enhancement succeeded
                    if not enhanced_path or not os.path.exists(enhanced_path):
                        import json
                        self.send_response(500)
                        self.send_header('Content-Type', 'application/json')
                        self.end_headers()
                        error_response = json.dumps({'error': 'Audio enhancement failed. Check server logs for details.'})
                        self.wfile.write(error_response.encode())
                        return
                    
                    # Read enhanced file
                    with open(enhanced_path, 'rb') as f:
                        enhanced_data = f.read()
                    
                    # Send response
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/octet-stream')
                    self.send_header('Content-Disposition', f'attachment; filename="{output_filename}"')
                    self.send_header('Content-Length', str(len(enhanced_data)))
                    self.end_headers()
                    self.wfile.write(enhanced_data)
                    
                    # Cleanup
                    try:
                        os.remove(input_path)
                        os.remove(enhanced_path)
                        os.rmdir(temp_dir)
                    except:
                        pass
                    
                except Exception as e:
                    import json
                    error_msg = str(e)
                    self.send_response(500)
                    self.send_header('Content-Type', 'application/json')
                    self.end_headers()
                    error_response = json.dumps({'error': error_msg})
                    self.wfile.write(error_response.encode())
                    import traceback
                    traceback.print_exc()
                
            except Exception as e:
                import json
                error_msg = str(e)
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                error_response = json.dumps({'error': error_msg})
                self.wfile.write(error_response.encode())
                import traceback
                traceback.print_exc()
        else:
            self.send_error(404)

def run_server():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    with socketserver.TCPServer(("", PORT), AudioEnhancementHandler) as httpd:
        print("=" * 60)
        print("🎵 Audio Enhancement Server")
        print("=" * 60)
        print(f"\n🌐 Server running at: http://localhost:{PORT}")
        print(f"   Open this URL in your browser to upload audio files")
        print(f"\n📁 Upload folder: {tempfile.gettempdir()}")
        print(f"\n⏹️  Press Ctrl+C to stop the server\n")
        print("=" * 60)
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n🛑 Server stopped.")
            sys.exit(0)

if __name__ == '__main__':
    run_server()
