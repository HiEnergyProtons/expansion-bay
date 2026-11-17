Expansion Bay website

Open index.html in a browser. Put ExpansionBay.zip next to it, or change the address in the Download section.

What is in the folder
  index.html, features.html, screenshots.html   The pages. All text is in the HTML.
  site.css                                      The stylesheet. The two typefaces (Inter, Commit Mono) are embedded in it.
  tv.js                                         Page script: the camera move, the picture on the screen, menu highlight.
  seq/                                          36 stills of the room, one per step of the camera move (WebP, 1280 x 720; f00-f35).
                                                The masks of the visible screen glass are inside tv.js.
  CREDITS.txt                                   Attribution and licences for every 3D model in the room.
  mkdownload.py                                 Fills in the size and checksum in the Download section (see Extras).
  img/                                          Screenshots, icons, and room.jpg, the first still with the picture on the screen, shown while the sequence
                                                loads and on small screens.

How the overview page behaves
  Wide window, motion allowed: scrolling plays a camera move through the room to the television. The room is a set of
  stills rendered offline with Blender (Cycles path tracing), not a live 3D scene. The picture on the screen is drawn live
  in the browser and fitted to the glass in every step (WebGL, following the curve of the tube and hidden behind the cabinet
  by the masks), so it stays sharp and animated. At the end of the move it fills the window and the sections sit on it as windows.
  If WebGL is not available, the same picture is fitted to the glass with CSS instead, and the camera move still plays.
  Phone, narrow window, reduced-motion setting, data saver, or seq/ missing: no camera move. room.jpg sits at the top and the
  same screen picture fills the window behind the page.
  Script off: the page still reads in full on a plain blue screen. Nothing depends on script to be readable.
  Features and Screenshots always use the flat screen. Their search and viewer use a few lines of inline script.

Extras
  Quick jump         Cmd or Ctrl + K on any page (and "/" outside the Features page) opens a window that lists every page, window and
                     Features item, with a filter. Up and Down select, Enter opens, Esc closes.
  Controller         A game controller works as a remote once it is connected and a button is pressed: D-pad or left stick,
                     Cross to open, Circle to go back, Triangle to the top, Start for quick jump.
  Sound              The speaker button at the right of the menu bar turns on small menu sounds. They are made in the browser (no sound
                     files) and are off until switched on; the choice is remembered.
  Month colour       The picture on the television follows the month, as the console's menu does. Add ?month=7 to the address to see another.
  Window in front    The window nearest the middle of the screen keeps a bright title bar; the others dim a little.
  Light and dark     The grid screenshot has a Dark / Light switch. The screenshot viewer can also be swiped on a touch screen.
  Reduce effects     A link in the footer turns off the room, the grain, the scan lines and the frame, and is remembered.
  Download details   Run  python3 mkdownload.py ExpansionBay.zip  in this folder (with the real zip next to index.html) and the size and
                     SHA-256 appear under the button, with a Copy button. Run it again after every new zip. On a PC the page also says it is a Mac app.
  All of these respect the reduced-motion setting, and none is needed to use the site.

Notes
  No external requests, fonts, analytics or cookies. Works from a folder (file://) or any web host.
  The room is built from third-party 3D models (console, television, controller, memory cards, game cases, music player, toy car, guitar controller)
  plus a desk, wall and lights made for this site. The posters, game covers and the screen artwork are original drawings.
  Every model is credited in CREDITS.txt with its author, source and licence (CC BY 4.0 for all except the console, which is MIT).
  The models carry the printing of the real hardware (PlayStation 2, Sony, Memory Card), so those marks appear in the pictures. They
  are trademarks of their owners; the site's footer already says the project is not affiliated with or endorsed by Sony. No Sony
  sounds or system software are used or imitated. The app icon shown on the screen is the one that ships with the app.
  The sequence is about 2.5 MB in total. A small grain tile (img/grain.png) is laid over the screen area.

Rebuilding
  The folder next to this one (ExpansionBay-website-source) holds the Blender scene, the render and post-processing scripts,
  the screen artwork (art.js), and the build script. The camera path and the glass corners are exported with every frame, which
  is how the live picture is lined up with the rendered screen.
