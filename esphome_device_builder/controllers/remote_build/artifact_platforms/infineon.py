"""Infineon PSoC 6 Zephyr build-tree files."""

from __future__ import annotations

TARGET_PLATFORM = "infineon"

BUILD_FILES: tuple[str, ...] = (
    ".west_build/zephyr/zephyr/zephyr.bin",
    ".west_build/zephyr/zephyr/zephyr.hex",
    ".west_build/zephyr/zephyr/zephyr.elf",
    ".west_build/zephyr/zephyr/zephyr.signed.bin",
    ".west_build/zephyr/zephyr/zephyr.signed.hex",
    ".west_build/zephyr/zephyr/zephyr.factory.hex",
)
