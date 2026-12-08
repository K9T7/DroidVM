# Official R566 reference candidate

Based on the device owner's working official 0.0.6.r566.g54005d71 APK (source 54005d71200d5432f67a0b1fa50c904df27251bc). The official embedded ARM64 archive and manifest SHA256 are pinned from the supplied APK. The original daemon and native source remain unchanged. The installed R13 binary and three libraries must match the reference phone byte for byte. The 696-byte reference wrapper is preserved, changing only the app-private path.

Fresh candidate package cn.classfun.droidvr deliberately avoids the official and earlier experimental packages and keeps the same socket path length. Stop other DroidVM daemons before using it. Do not uninstall working versions, do not reuse a running VM disk, and do not flash any kernel modules. Separate app state and permissions mean device testing is still necessary. Development signing is not compatible with official updates. Windows R12 auxiliary disk and Graphics Center remain available.

No bypass of VM start admission and no daemon source patch. Wrapper tests confirm unsupported stylus is omitted while mouse, touch, keyboard and GPU arguments remain intact.