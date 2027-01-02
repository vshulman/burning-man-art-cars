# Driving keys after leaving the page

After switching tabs and coming back, forward and back could do nothing for a while. Left Shift is the handbrake and stronger than every engine, and a browser may never report that it was let go.

Now Shift counts only while the browser says it is down, and leaving the page or pressing Cmd, Ctrl or Alt lets go of every key. A driving key also takes over from the on-screen stick.

- `install.py <site>` puts it in, `install.py <site> undo` takes it out. Only `app.js` changes.
- `test.js <name> <port>` tests a site served on that port. It reads three.js from `/tmp/cdn`. Before: forward and back gave 0 m/s with a lost Shift. After: 8.2 and -5.0 m/s, and the real handbrake still holds.
