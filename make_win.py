import base64, json, os, shutil, subprocess

os.makedirs("win_app", exist_ok=True)
shutil.copy("logo.jpeg", "win_app/logo.jpeg")
shutil.copy("splash.jpeg", "win_app/splash.jpeg")

subprocess.run("python -m pip install -q pillow", shell=True, check=False)
from PIL import Image
Image.open("logo.jpeg").resize((256, 256)).save("win_app/icon.png", "PNG")

pkg = {"name":"ambitious-learning","version":"1.0.0","main":"main.js","build":{"appId":"com.ambitious.learning.win","productName":"Ambitious Learning","win":{"target":"portable","icon":"icon.png"}}}
open("win_app/package.json", "w").write(json.dumps(pkg))

u = base64.b64decode("aHR0cHM6Ly9hbWJpdGlvdXMtbGVhcm5pbmcudmVyY2VsLmFwcA==").decode()

main_js = '''const { app, BrowserWindow, ipcMain } = require('electron');
const fs = require('fs'), path = require('path');
const pinFile = path.join(app.getPath('userData'), 'pin.txt');

app.whenReady().then(() => {
  const win = new BrowserWindow({
    width: 1200, height: 800, title: 'Ambitious Learning',
    backgroundColor: '#061038',
    icon: path.join(__dirname, 'icon.png'), autoHideMenuBar: true,
    webPreferences: { nodeIntegration: true, contextIsolation: false }
  });
  win.setContentProtection(true);
  win.loadFile('splash.html');
  ipcMain.on('check-pin', (e, p) => {
    const saved = fs.existsSync(pinFile) ? fs.readFileSync(pinFile, 'utf8') : '';
    if (!saved) { fs.writeFileSync(pinFile, p); win.loadURL('TARGET_URL'); }
    else if (saved === p) { win.loadURL('TARGET_URL'); }
    else { e.reply('pin-err'); }
  });
  ipcMain.on('has-pin', (e) => { e.returnValue = fs.existsSync(pinFile); });
});
app.on('window-all-closed', () => app.quit());'''.replace("TARGET_URL", u)
open("win_app/main.js", "w").write(main_js)

html = '''<!DOCTYPE html><html><body style="margin:0;background:#061038;color:#fff;font-family:sans-serif;display:flex;align-items:center;justify-content:center;height:100vh;overflow:hidden">
<img id="sp" src="splash.jpeg" style="height:100vh;object-fit:contain">
<div id="ld" style="position:fixed;bottom:30px;color:#FACC15;font-size:18px;font-weight:bold">Loading...</div>
<div id="bx" style="display:none;background:#0f172a;padding:30px;border-radius:16px;border:1px solid #FACC15;text-align:center;width:300px">
<h3 id="tt" style="margin-top:0;color:#FACC15"></h3>
<input id="pi" type="password" maxlength="4" placeholder="••••" style="font-size:24px;text-align:center;width:140px;padding:8px;letter-spacing:8px"><br><br>
<button id="bt" onclick="go()" style="background:#FACC15;color:#061038;border:none;padding:10px 24px;font-weight:bold;border-radius:8px;cursor:pointer">Unlock</button>
<p id="er" style="color:#f87171;font-size:13px"></p></div>
<script>
const { ipcRenderer } = require('electron');
setTimeout(() => {
  document.getElementById('sp').style.display='none';
  document.getElementById('ld').style.display='none';
  document.getElementById('bx').style.display='block';
  const has = ipcRenderer.sendSync('has-pin');
  document.getElementById('tt').innerText = has ? 'Enter 4-Digit App PIN' : 'Create 4-Digit App PIN';
}, 3200);
function go(){ const v=document.getElementById('pi').value; if(v.length===4){ document.getElementById('bt').innerText='Opening...'; ipcRenderer.send('check-pin', v); } else document.getElementById('er').innerText='Enter 4 digits'; }
ipcRenderer.on('pin-err', () => { document.getElementById('bt').innerText='Unlock'; document.getElementById('er').innerText='Wrong PIN!'; });
</script></body></html>'''
open("win_app/splash.html", "w").write(html)

subprocess.run("npm install --save-dev electron electron-builder", cwd="win_app", shell=True, check=True)
subprocess.run("npx electron-builder --win portable", cwd="win_app", shell=True, check=True)
exe = [f for f in os.listdir("win_app/dist") if f.endswith(".exe")][0]
shutil.copy("win_app/dist/" + exe, "Ambitious-Learning-Windows.exe")
subprocess.run(["git", "config", "user.name", "bot"], check=True)
subprocess.run(["git", "config", "user.email", "bot@github.com"], check=True)
subprocess.run(["git", "add", "Ambitious-Learning-Windows.exe"], check=True)
subprocess.run(["git", "commit", "-m", "Fix Base64 URL in Windows App"], check=True)
subprocess.run(["git", "pull", "--rebase", "-X", "ours"], check=True)
subprocess.run(["git", "push"], check=True)
