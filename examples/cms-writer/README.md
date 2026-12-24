# CMS8S006DC32FP and CMS-WRITER V8

Run `pio run` for a bare-metal SDCC build. On Windows, `pio run -t cms-check`
prepares the ROM and prints its CRC without accessing USB. On first use,
PlatformIO downloads the [standalone uploader](https://github.com/yanxke/cms-writer-cli)
and its USB patch. Setup checks for .NET Framework 4.8, downloads and verifies
CMS Writer Pro V1.02.24 from Cmsemicon, patches a local copy and installs the precompiled CLI.
If prompted, install the framework and retry.

The example uses `upload_flags = --dry-run` so `pio run -t upload` is offline too.
For your own firmware, select a slot (0–49), close Writer Pro, connect the V8
in USB mode and remove the dry-run flag to stage an empty slot. Only use
`--replace` when you intend to overwrite the selected slot.

Upload stages a ROM-only profile on the programmer. It uses the internal
5 V supply. Check target compatibility and wiring and disconnect external
power before connecting the target. Select the slot in Programming mode,
check the ROM CRC and press red to burn. Return to USB mode and run
`pio run -t cms-verify` to compare the actual target ROM with the build.
