# SPDX-License-Identifier: Apache-2.0
import sys

from platformio.public import PlatformBase


class Intel_mcs51Platform(PlatformBase):
    def configure_default_packages(self, options, targets):
        super().configure_default_packages(options, targets)
        protocol = options.get("upload_protocol")
        if not protocol and options.get("board"):
            protocol = self.board_config(options["board"]).get("upload.protocol", "")

        # Core enables every uploader on upload. Keep this Windows-only tool
        # out of ordinary builds and unrelated boards.
        cms = protocol == "cms-writer"
        if cms:
            for name in ("tool-stcgal", "tool-vnproch55x"):
                self.packages[name]["optional"] = True
        self.packages["tool-cms-writer"]["optional"] = not (
            cms and sys.platform == "win32"
            and any(t in targets for t in ("upload", "cms-check", "cms-verify"))
        )
