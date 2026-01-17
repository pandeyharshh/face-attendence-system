const { app, BrowserWindow, ipcMain } = require('electron');
const path = require('path');
const { spawn, exec } = require('child_process');
const fs = require('fs');

let mainWindow;

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 600,
    height: 500,
    webPreferences: {
      nodeIntegration: true,
      contextIsolation: false
    },
    title: "Face Recognition Launcher",
    icon: path.join(__dirname, 'Photos/new.ico'),
    autoHideMenuBar: true
  });

  mainWindow.loadFile('index.html');
}

app.whenReady().then(() => {
  createWindow();

  mainWindow.webContents.once('did-finish-load', () => {
    startSystem();
  });
});

app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') app.quit();
});

async function startSystem() {
  try {
    // Step 1: Start XAMPP
    mainWindow.webContents.send('status-update', { id: 'xampp', state: 'active' });
    mainWindow.webContents.send('log', 'Checking XAMPP directories...');

    const xamppPath = 'C:\\xampp'; // Configure this if needed
    const mysqlStart = path.join(xamppPath, 'mysql_start.bat');
    const apacheStart = path.join(xamppPath, 'apache_start.bat');

    if (fs.existsSync(mysqlStart) && fs.existsSync(apacheStart)) {
      mainWindow.webContents.send('log', 'Found XAMPP scripts. Starting MySQL...');
      spawn(mysqlStart, [], { detached: true, stdio: 'ignore', windowsHide: true }).unref();

      mainWindow.webContents.send('log', 'Starting Apache...');
      spawn(apacheStart, [], { detached: true, stdio: 'ignore', windowsHide: true }).unref();

      // Give it a moment to initialize
      mainWindow.webContents.send('log', 'Waiting for servers to warm up...');
      await new Promise(resolve => setTimeout(resolve, 3000));

      mainWindow.webContents.send('status-update', { id: 'xampp', state: 'done' });
    } else {
      mainWindow.webContents.send('log', 'WARNING: XAMPP start scripts not found at ' + xamppPath);
      mainWindow.webContents.send('log', 'Assuming Database is already running or handled externally.');
      mainWindow.webContents.send('status-update', { id: 'xampp', state: 'alert' }); // visual state for warning?
    }

    // Step 2: Start Python App
    mainWindow.webContents.send('status-update', { id: 'app', state: 'active' });
    mainWindow.webContents.send('log', 'Spawning Python process...');

    const pythonScript = path.join(__dirname, 'attendance.py');
    const pythonProcess = spawn('py', ['-3.12', pythonScript], {
      cwd: __dirname,
      windowsHide: true
    });

    pythonProcess.stdout.on('data', (data) => {
      const msg = data.toString().trim();
      console.log(`Python stdout: ${msg}`);
      mainWindow.webContents.send('log', `App: ${msg}`);
    });

    pythonProcess.stderr.on('data', (data) => {
      console.error(`Python stderr: ${data}`);
      mainWindow.webContents.send('log', `App Error: ${data}`);
    });

    pythonProcess.on('spawn', () => {
      mainWindow.webContents.send('status-update', { id: 'app', state: 'done' });
      mainWindow.webContents.send('log', 'Application launched successfully!');

      // Optional: Close launcher after a delay or keep open for logs
      // setTimeout(() => mainWindow.close(), 5000); 
    });

    pythonProcess.on('close', (code) => {
      mainWindow.webContents.send('log', `Application exited with code ${code}`);
      app.quit();
    });

  } catch (error) {
    mainWindow.webContents.send('log', `CRITICAL ERROR: ${error.message}`);
    mainWindow.webContents.send('status-update', { id: 'app', state: 'error' });
  }
}
