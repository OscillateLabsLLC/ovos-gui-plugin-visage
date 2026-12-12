# Changelog

## [1.1.0](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/compare/ovos-gui-plugin-visage-v1.0.0...ovos-gui-plugin-visage-v1.1.0) (2026-12-12)


### Features

* a control panel page for Visage's face and window ([0551e9e](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/0551e9e3c5c0a1304caa2d9302dad82f078a4aaf))

## [1.0.0](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/compare/ovos-gui-plugin-visage-v0.1.0...ovos-gui-plugin-visage-v1.0.0) (2026-12-12)


### ⚠ BREAKING CHANGES

* **protocol:** idle is {"type": "idle", "session_id": ...} and is no longer sent to clients of other sessions.

### Features

* add replay server and dump client tools ([77c0cb2](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/77c0cb2c826d88dc07a77af8b5101ad0639635b5))
* GUI-1 adapter prototype, the wire that served the Visage reference run ([117ceef](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/117ceefdd614e705e163400e7e0cfdb9b1401c58))
* **mirror:** snapshot carries the last ambient payload per topic ([cc6aa6b](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/cc6aa6bd88b3fefd4b0eefb4dfa61a2c2cb81ec7))
* **plugin:** forward legacy skill pages as template frames ([a6b166b](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/a6b166b21b5984b0bff5262be8dad610426a54c8))
* **protocol:** idle carries session_id and reaches only its session ([097e5f0](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/097e5f0b012dd75e9794e7196eaead0c60aed177))
* **protocol:** template frames and snapshot entries carry index and page_count ([f770f29](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/f770f29e49817ef37552f27cb52081b636f8626e))
* relay ovos-gui adapter calls to Visage over GUI-1 websocket ([b3fb7bc](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/b3fb7bcb9e868eb612fa6a8182a7355443509ca7))
* **server:** forward interaction and focus client frames to the bus ([8d9e801](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/8d9e80110a8a77357a7117101118ee2d2f0b6657))


### Bug Fixes

* **mirror:** keep other sessions' snapshots on idle ([5a08c5a](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/5a08c5ab683e1fa79e5889be64d1dfbd937011ac))


### Documentation

* add GUI-1 wire protocol spec ([83bce44](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/83bce44df48737e5c8811feae0024daaf744304a))
* add README with install, config and replay instructions ([78b4fe3](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/78b4fe3f07e26890bef4c35bb673bb2029adb755))
* **wire:** a client with content ignores a device-wide idle ([77b849b](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/77b849bc6411fb791f648be95a9970deb9584f9e))
* **wire:** optional index and page_count on template and snapshot ([4a2bca4](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/4a2bca45d5a3c95b9f588316c37913ce95301d56))
* **wire:** per-session idle, client frames, ambient snapshot ([658cc3f](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/658cc3fdd01a07fff9aab60cf9cdc10ebc77a079))
* **wire:** status frames carry session_id ([08fe6d8](https://github.com/OscillateLabsLLC/ovos-gui-plugin-visage/commit/08fe6d8087d0b7aee62d53ff311c51240192dd08))
