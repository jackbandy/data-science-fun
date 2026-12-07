# NOTICE: written by an LLM coding agent (Claude Opus 5.5) in December 2026; not yet reviewed line by line.
#
# Renders docs/assets/rara-avis/rara-avis-orbit.mp4 from index.html in this folder.
#
#   1. python3 capture_server.py /path/to/empty/frames-dir        (serves this folder on http://localhost:8765)
#   2. open in Safari:
#      http://localhost:8765/index.html?capture&light&fly&n=2160&revs=3&scale=2&focusX=0.64&zoom=0.95
#      and wait until the tab title reads "capture done" (frames arrive as frames-dir/0000.jpg ...).
#      Keep that window in front: a hidden tab is throttled. To resume, add &start=<first missing frame>.
#   3. ffmpeg -framerate 30 -i frames-dir/%04d.jpg -vf "scale=1920:1080:flags=lanczos" \
#        -c:v libx264 -preset slow -crf 24 -pix_fmt yuv420p -movflags +faststart \
#        ../../docs/assets/rara-avis/rara-avis-orbit.mp4
import http.server
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1])
os.makedirs(OUT, exist_ok=True)


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=HERE, **kwargs)

    def do_POST(self):
        name = self.path.rsplit("/", 1)[-1]
        if not self.path.startswith("/frame/") or not name.isdigit():
            self.send_error(404)
            return
        body = self.rfile.read(int(self.headers["Content-Length"]))
        with open(os.path.join(OUT, "%04d.jpg" % int(name)), "wb") as f:
            f.write(body)
        self.send_response(204)
        self.end_headers()

    def log_message(self, *args):
        pass


http.server.ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
