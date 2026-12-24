# Intel MCS-51 (8051): development platform for [PlatformIO](https://platformio.org)
[![Build Status](https://github.com/platformio/platform-intel_mcs51/workflows/Examples/badge.svg)](https://github.com/platformio/platform-intel_mcs51/actions)

The Intel MCS-51 (commonly termed 8051) is an internally Harvard architecture, complex instruction set computer (CISC) instruction set, single chip microcontroller (µC) series developed by Intel in 1980 for use in embedded systems.

* [Home](https://registry.platformio.org/platforms/platformio/intel_mcs51) (home page in PlatformIO Registry)
* [Documentation](https://docs.platformio.org/page/platforms/intel_mcs51.html) (advanced usage, packages, boards, frameworks, etc.)

## CMS-WRITER V8 fork

Use this in your own project's `platformio.ini` with Git and PlatformIO Core 6.

```ini
[env:cms8s006]
platform = https://github.com/yanxke/platform-intel_mcs51.git#cms-writer
board = cms8s006dc32fp
upload_protocol = cms-writer
custom_cms_slot = 31
```

Run `pio run -t cms-check` on Windows for automatic setup and an offline CRC.
See the [example and programming steps](examples/cms-writer/) before using upload.
Run `pio pkg update` to refresh installed dependencies.

The daily [sync workflow](https://github.com/yanxke/platform-intel_mcs51/actions/workflows/sync-upstream.yml) fast-forwards
`develop` from PlatformIO, merges into `cms-writer`, then updates `sync`. Conflicts
stop the workflow. Keep fork automation on `sync` and submit changes from
`cms-writer` against PlatformIO's `develop`. Before submission, coordinate a
Registry release of the [source tool](https://github.com/yanxke/cms-writer-cli)
and replace the Git pin with the agreed package owner and version.

# Usage

1. [Install PlatformIO](https://platformio.org)
2. Create PlatformIO project and configure a platform option in [platformio.ini](https://docs.platformio.org/page/projectconf.html) file:

## Stable version

```ini
[env:stable]
platform = intel_mcs51
board = ...
...
```

## Development version

```ini
[env:development]
platform = https://github.com/platformio/platform-intel_mcs51.git
board = ...
...
```

# Configuration

Please navigate to [documentation](https://docs.platformio.org/page/platforms/intel_mcs51.html).
