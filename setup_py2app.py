"""
Alternative setup script using py2app for building Mac application bundle.
This is an alternative to PyInstaller that creates native Mac .app bundles.
"""

from setuptools import setup
import os
import sys

# Application metadata
APP_NAME = 'FindingExcellence'
VERSION = '1.0.0'
DESCRIPTION = 'A powerful tool for finding and searching Excel files on Mac OS'

# Main script
APP = ['main.py']

# Data files and resources
DATA_FILES = [
    ('resources', ['resources/app_icon.svg']),
]

# py2app options
OPTIONS = {
    'argv_emulation': True,
    'iconfile': 'build_resources/icons/app_icon.icns' if os.path.exists('build_resources/icons/app_icon.icns') else None,
    'plist': {
        'CFBundleName': APP_NAME,
        'CFBundleDisplayName': APP_NAME,
        'CFBundleIdentifier': 'com.findingexcellence.app',
        'CFBundleVersion': VERSION,
        'CFBundleShortVersionString': VERSION,
        'CFBundleExecutable': APP_NAME,
        'CFBundleIconFile': 'app_icon.icns',
        'LSMinimumSystemVersion': '10.14.0',
        'NSHighResolutionCapable': True,
        'NSAppleScriptEnabled': False,
        'NSRequiresAquaSystemAppearance': False,
        'LSApplicationCategoryType': 'public.app-category.productivity',
        'NSSupportsAutomaticGraphicsSwitching': True,
        'CFBundleDocumentTypes': [
            {
                'CFBundleTypeExtensions': ['xls', 'xlsx', 'xlsm'],
                'CFBundleTypeName': 'Microsoft Excel Document',
                'CFBundleTypeRole': 'Viewer',
                'LSHandlerRank': 'Alternate'
            }
        ],
        'NSDesktopFolderUsageDescription': 'This app searches for Excel files in your Documents and Downloads folders.',
        'NSDocumentsFolderUsageDescription': 'This app searches for Excel files in your Documents folder.',
        'NSDownloadsFolderUsageDescription': 'This app searches for Excel files in your Downloads folder.',
    },
    'packages': ['tkinter', 'pandas', 'openpyxl', 'tkcalendar', 'xlrd'],
    'includes': [
        'core.config_manager',
        'core.content_search', 
        'core.excel_processor',
        'core.file_search',
        'ui.main_window',
        'ui.search_panel',
        'ui.results_panel',
        'ui.content_search_panel',
        'ui.dialogs',
        'ui.keyboard_shortcuts',
        'utils.export',
        'utils.logging_setup'
    ],
    'excludes': [
        'matplotlib',
        'numpy.distutils',
        'distutils',
        'setuptools',
        'pip',
        'wheel'
    ],
    'optimize': 2,
    'compressed': True,
    'strip_debug_info': True,
}

# Setup configuration
setup(
    name=APP_NAME,
    version=VERSION,
    description=DESCRIPTION,
    author='FindingExcellence Team',
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
    install_requires=[
        'pandas>=1.5.0',
        'openpyxl>=3.0.0',
        'tkcalendar>=1.6.0',
        'xlrd>=2.0.0',
    ],
    python_requires='>=3.8',
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: MIT License',
        'Operating System :: MacOS :: MacOS X',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
        'Topic :: Office/Business',
        'Topic :: Utilities',
    ],
)
