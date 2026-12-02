# AyuGram Clean Seek

A compatibility-first plugin project intended to remove the intrusive white seek overlay shown while seeking through videos in AyuGram.

## Current status

**Diagnostics only — no visual modification is enabled yet.**

The first package failed on the user's installation with:

```
ImportError: cannot import name 'get_method' from 'hook_utils'
```

The current diagnostic plugin imports `hook_utils` dynamically, reports the symbols exported by the installed app, and deliberately registers no hooks. This avoids repeating the broken import and prevents accidental changes to video playback.

## Target environment

- User-reported client build: AyuGram 13.1.1 (72379)
- Device used for testing: Samsung Galaxy S22, SC-51C
- Plugin runtime: Python / Chaquopy-based plugin engine
- Target behavior: remove only the large white seek overlay; preserve seek gestures, seek arrows, and time indicator.

## Install diagnostic build

1. Download `ayugram_clean_seek.plugin` from this repository.
2. Import it into the client's plugin manager.
3. Install and enable it.
4. Open the plugin log and copy the lines beginning with `hook_utils exports:` and `hook_utils.`.
5. Send those lines with the exact client version/build.

This diagnostic build does **not** change the appearance of video seeking.

## Development rule

Do not add a method hook until the exact target class/method and the installed runtime API have been verified. The overlay must be traced to its real drawing code before attempting to suppress it.

## License

MIT
