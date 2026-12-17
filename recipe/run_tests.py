import os
import sys

# Disable the shadow window: it opens a window at import time, which
# needs a display on Linux.
os.environ['PYGLET_SHADOW_WINDOW'] = '0'

import pyglet
import pyglet.app
import pyglet.extlibs
import pyglet.libs

# Skip to avoid having to install audio drivers.
# import pyglet.media.drivers.openal
# import pyglet.media.drivers.pulse

import pyglet.media.codecs.ffmpeg
import pyglet.media
import pyglet.media.drivers
import pyglet.font
import pyglet.gl
import pyglet.graphics
import pyglet.image
import pyglet.image.codecs
import pyglet.input
import pyglet.text
import pyglet.text.formats
import pyglet.window

# Platform-specific tests.
if sys.platform == 'win32':
    import pyglet.libs.win32
    import pyglet.window.win32
    import pyglet.media.drivers.directsound
elif sys.platform == 'darwin':
    import pyglet.libs.darwin
    import pyglet.libs.darwin.cocoapy
    import pyglet.window.cocoa
elif sys.platform == 'linux':
    import pyglet.libs.x11
    import pyglet.libs.x11.xf86vmode
    import pyglet.libs.x11.xinerama
    import pyglet.libs.x11.xinput
    import pyglet.libs.x11.xlib
    import pyglet.libs.x11.xrandr
    import pyglet.libs.x11.xrender
    import pyglet.libs.x11.xsync

    # Regression test for conda-forge/pyglet-feedstock#116: libGL must be
    # provided by the conda environment.
    import pyglet.lib
    pyglet.lib.load_library('GL')

    import pyglet.window.xlib
