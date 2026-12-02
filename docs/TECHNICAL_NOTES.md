# Technical notes

## Known failure

The initial package stopped during module import:

`ImportError: cannot import name 'get_method' from 'hook_utils'`

The failure occurs before plugin initialization. It is not evidence that the target drawing method was found or that the visual overlay can be safely replaced.

## Investigation sequence

1. Inspect runtime exports from `hook_utils` without importing optional symbols at module scope.
2. Confirm which reflection and hook APIs exist in this exact app build.
3. Identify the video seek overlay's drawing class and method from the matching client source/build.
4. Verify method signature and call path.
5. Implement the narrowest possible hook.
6. Test forward/back seek, pause/resume, full-screen, picture-in-picture, and non-video media.
7. Keep a rollback build available.

## Safety constraints

- Never replace an entire video rendering method unless unavoidable and fully understood.
- Never disable seek gestures or playback controls.
- Do not hook guessed class or method names.
- Fail closed: if a target cannot be found, log and leave the app unchanged.
