[app]
title = Noc Sudan
package.name = nocsudan
package.domain = org.nocsudan
source.dir = .
source.include_exts = py,png,jpg,ttf,kv,json
source.include_patterns = assets/*,screens/*,kv/*,locales/*
source.exclude_dirs = .github,bin,.buildozer,__pycache__
version = 1.0.0
requirements = python3,kivy==2.3.0,requests,urllib3,chardet,idna,certifi,arabic-reshaper==3.0.0,python-bidi==0.4.2,six
icon.filename = %(source.dir)s/assets/icon.png
orientation = portrait
fullscreen = 0
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 34
android.minapi = 24
android.build_tools_version = 34.0.0
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.allow_backup = True
[buildozer]
log_level = 2
warn_on_root = 1
