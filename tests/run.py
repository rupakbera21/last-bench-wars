from pathlib import Path
import tempfile, subprocess, sys, time, shutil
root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as work:
    for src in Path(__file__).parent.glob('*.py'):
        shutil.copy(src, work)
    server = subprocess.Popen([sys.executable, '-m','http.server','8152','--bind','127.0.0.1','--directory',str(root/'public')], stderr=subprocess.DEVNULL)
    try:
        time.sleep(.45)
        if server.poll() is not None:
            raise RuntimeError('Port 8152 unavailable')
        for suite in ['unlock18.py','audio18.py','fallback18.py','first_run.py','comics.py','gestures.py full','teacher.py','mission.py','features17.py','cold17.py','balance17.py','perf17.py']:
            for kind in [[],['touch']]:
                subprocess.run([sys.executable,*suite.split(),*kind],cwd=work,check=True,timeout=225)
    finally:
        server.terminate()
        server.wait()
