# Changelog

## 1.0.1-diagnostics

- Removed the unsupported top-level import of `get_method`.
- Added runtime inspection of the installed `hook_utils` exports.
- Added defensive logging for SDK compatibility.
- No video hooks are registered; playback behavior remains unchanged.

## 1.0.0

- Initial experimental build.
- Failed to load on the target installation because `hook_utils.get_method` was unavailable.
