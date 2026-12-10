// Copies the website (the repo root) into www/, which Capacitor bundles into the app.
// The app is exactly the published page: index.html plus its data folders and icon.
const fs = require('fs'), path = require('path');
const root = path.join(__dirname, '..'), www = path.join(__dirname, 'www');
fs.rmSync(www, { recursive: true, force: true });
fs.mkdirSync(www);
for (const f of ['index.html', 'apple-touch-icon.png', 'flags.png', 'cities', 'coast']) {
  const src = path.join(root, f);
  if (fs.existsSync(src)) fs.cpSync(src, path.join(www, f), { recursive: true });
}
console.log('Copied the web app into www/');
