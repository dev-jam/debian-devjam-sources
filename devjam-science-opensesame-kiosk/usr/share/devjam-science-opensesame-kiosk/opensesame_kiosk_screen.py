# Copyright (C) 2026 Bob Rosbag <mail@bobrosbag.nl>
# SPDX-License-Identifier: GPL-3.0-or-later
"""Operator screen of the OpenSesame kiosk (devjam-opensesame-kiosk-session).

A full-screen window with a message, where the logs go (EXPDATA or RAM),
the mounted USB sticks, an optional subject number field, an optional
resolution list and buttons. The exit status is the code of the button that
was pressed, as with xmessage:

    PYTHON -I opensesame_kiosk_screen.py
        --buttons "Start:0,Files:10,Power off:20" [--default Start]
        [--title TEXT] [--text TEXT] [--location TEXT] [--ram] [--usb TEXT]
        [--subject N] [--resolutions WxH,WxH --resolution WxH [--native WxH]]

PYTHON is any Python with PyQt6: python3 (python3-pyqt6) or the PsychoPy
venv's, which is why this file has no #! line and is not executable.

With --subject the field starts at N; with --resolutions a list offers those
resolutions and starts at --resolution (--native marks the screen's native
one). When a button is pressed the chosen values are printed on stdout, one
per line: "subject=N" and "resolution=WxH", for those that were shown. Return presses the default button; Escape
and closing the window do nothing. The window covers the whole screen, so
it gets the keyboard also without a window manager.
"""

import argparse
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QCursor, QFont, QKeySequence, QShortcut
from PyQt6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
                             QLabel, QPushButton, QSpinBox, QVBoxLayout,
                             QWidget)

SUBJECT_MAX = 999999
# Python itself exits with 1 (traceback) or 2 (argparse); button codes
# must differ from those, so the session can tell a crash from a choice.
RESERVED_CODES = (1, 2)


def parse_buttons(text):
    """'Start:0,Files:10' -> [('Start', 0), ('Files', 10)]"""
    buttons = []
    for item in text.split(','):
        label, sep, code = item.rpartition(':')
        if not sep or not label or not code.isdigit():
            raise argparse.ArgumentTypeError(
                f'button {item!r}: expected LABEL:CODE')
        if int(code) in RESERVED_CODES or int(code) > 255:
            raise argparse.ArgumentTypeError(
                f'button {item!r}: code must be 0 or 3-255')
        buttons.append((label, int(code)))
    return buttons


def parse_resolution(text):
    """'1920x1080' -> '1920x1080'; anything else is an error."""
    width, sep, height = text.partition('x')
    if not sep or not width.isdigit() or not height.isdigit():
        raise argparse.ArgumentTypeError(f'{text!r}: expected WIDTHxHEIGHT')
    return text


def parse_resolutions(text):
    """'1920x1080,3840x2160' -> ['1920x1080', '3840x2160']"""
    return [parse_resolution(item) for item in text.split(',')]


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--buttons', type=parse_buttons, required=True,
                        help='comma-separated LABEL:CODE pairs')
    parser.add_argument('--default', help='label of the Return button')
    parser.add_argument('--title', default='OpenSesame kiosk')
    parser.add_argument('--text', default='')
    parser.add_argument('--location', default='',
                        help='where the logs go')
    parser.add_argument('--ram', action='store_true',
                        help='the logs are in RAM: show the location in red')
    parser.add_argument('--usb', default='',
                        help='mounted USB sticks, one line')
    parser.add_argument('--subject', type=int,
                        help='show a subject number field with this value')
    parser.add_argument('--resolutions', type=parse_resolutions,
                        help='show a list of these resolutions (WxH,WxH)')
    parser.add_argument('--resolution', type=parse_resolution,
                        help='the resolution the list starts at')
    parser.add_argument('--native', type=parse_resolution,
                        help="the screen's native resolution, marked in the list")
    args = parser.parse_args(argv)
    labels = [label for label, _ in args.buttons]
    if args.default is None:
        args.default = labels[0]
    elif args.default not in labels:
        parser.error(f'--default {args.default!r} is not a button label')
    if args.subject is not None and not 0 <= args.subject <= SUBJECT_MAX:
        parser.error(f'--subject must be 0-{SUBJECT_MAX}')
    if args.resolutions is None:
        if args.resolution is not None:
            parser.error('--resolution needs --resolutions')
    elif args.resolution is None:
        args.resolution = args.resolutions[0]
    elif args.resolution not in args.resolutions:
        parser.error(f'--resolution {args.resolution!r} is not in --resolutions')
    return args


class Screen(QWidget):
    def __init__(self, args):
        super().__init__()
        self.args = args
        self.code = None
        self.spin = None
        self.combo = None
        self.default_button = None

        self.setWindowTitle(args.title)
        self.setStyleSheet(
            'QWidget { color: #e8eaed; }'
            'Screen { background: #202124; }'
            'QFrame#panel { background: #2d2e31; border-radius: 12px; }'
            'QLabel { background: transparent; }'
            'QLabel#location { padding: 8px; border-radius: 6px; }'
            'QPushButton { background: #3c4043; border: 2px solid #5f6368;'
            ' border-radius: 6px; padding: 10px 24px; }'
            'QPushButton:default, QPushButton:focus { border-color: #8ab4f8; }'
            'QSpinBox, QComboBox { background: #e8eaed; color: #202124; padding: 4px; }'
            'QComboBox QAbstractItemView { background: #e8eaed; color: #202124;'
            ' selection-background-color: #8ab4f8; }')

        panel = QFrame(objectName='panel')
        box = QVBoxLayout(panel)
        box.setContentsMargins(40, 32, 40, 32)
        box.setSpacing(18)

        title = QLabel(args.title)
        title.setObjectName('title')
        title.setWordWrap(True)
        box.addWidget(title)
        self.title = title

        if args.text:
            text = QLabel(args.text)
            text.setWordWrap(True)
            text.setTextInteractionFlags(Qt.TextInteractionFlag.NoTextInteraction)
            box.addWidget(text)

        if args.location:
            location = QLabel(args.location, objectName='location')
            location.setWordWrap(True)
            colour = '#b3261e' if args.ram else '#1e6b34'
            location.setStyleSheet(f'background: {colour}; color: white;')
            box.addWidget(location)

        if args.usb:
            usb = QLabel(args.usb)
            usb.setWordWrap(True)
            box.addWidget(usb)

        if args.subject is not None:
            row = QHBoxLayout()
            row.addWidget(QLabel('Subject number:'))
            self.spin = QSpinBox()
            self.spin.setRange(0, SUBJECT_MAX)
            self.spin.setValue(args.subject)
            self.spin.setButtonSymbols(QSpinBox.ButtonSymbols.NoButtons)
            self.spin.setMinimumWidth(200)
            row.addWidget(self.spin)
            row.addStretch()
            box.addLayout(row)

        if args.resolutions is not None:
            row = QHBoxLayout()
            row.addWidget(QLabel('Resolution:'))
            self.combo = QComboBox()
            for resolution in args.resolutions:
                label = resolution
                if resolution == args.native:
                    label += ' (native)'
                self.combo.addItem(label, resolution)
            self.combo.setCurrentIndex(args.resolutions.index(args.resolution))
            self.combo.setMinimumWidth(320)
            row.addWidget(self.combo)
            row.addStretch()
            box.addLayout(row)

        buttons = QHBoxLayout()
        buttons.addStretch()
        for label, code in args.buttons:
            button = QPushButton(label)
            button.setAutoDefault(False)
            button.clicked.connect(lambda _checked, c=code: self.choose(c))
            if label == args.default:
                button.setDefault(True)
                self.default_button = button
            buttons.addWidget(button)
        box.addLayout(buttons)

        # Return and Enter press the default button, also while the subject
        # field has the focus (QSpinBox would otherwise keep the key)
        for key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            QShortcut(QKeySequence(key), self, activated=self.default_button.click,
                      context=Qt.ShortcutContext.WindowShortcut)

        outer = QVBoxLayout(self)
        outer.addStretch()
        middle = QHBoxLayout()
        middle.addStretch()
        middle.addWidget(panel, 3)
        middle.addStretch()
        outer.addLayout(middle)
        outer.addStretch()

    def scale_fonts(self, screen_height):
        size = max(14, screen_height // 50)
        font = QFont(self.font())
        font.setPixelSize(size)
        self.setFont(font)
        big = QFont(font)
        big.setPixelSize(int(size * 1.5))
        big.setBold(True)
        self.title.setFont(big)

    def choose(self, code):
        self.code = code
        if self.spin is not None:
            self.spin.interpretText()
            print(f'subject={self.spin.value()}', flush=True)
        if self.combo is not None:
            print(f'resolution={self.combo.currentData()}', flush=True)
        QApplication.exit(code)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            event.accept()          # no way out but the buttons
        else:
            super().keyPressEvent(event)

    def closeEvent(self, event):
        if self.code is None:
            event.ignore()


def main(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    app = QApplication(sys.argv[:1])
    screen = Screen(args)
    geometry = app.primaryScreen().geometry()
    screen.scale_fonts(geometry.height())
    screen.setGeometry(geometry)
    screen.showFullScreen()
    screen.raise_()
    screen.activateWindow()
    # Without a window manager the keyboard goes to the window under the
    # pointer; the window covers the screen, but put the pointer on it.
    QCursor.setPos(geometry.center())
    if screen.spin is not None:
        screen.spin.setFocus()
        screen.spin.selectAll()
    else:
        screen.default_button.setFocus()
    return app.exec()


if __name__ == '__main__':
    sys.exit(main())
