"""Проверки стартовых скриптов без создания окна Tk."""

from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, call, patch

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "src"))

from emulator import ShellEmulator
from vfs import VFS


class StartupScriptTests(unittest.TestCase):
    """Проверяет завершение скрипта и закрытие окна."""

    def setUp(self):
        """Подменяет окно и вывод, сохраняя настоящую VFS."""
        self.app = ShellEmulator.__new__(ShellEmulator)
        self.app.prompt = "$ "
        self.app.root = Mock()
        self.app.write = Mock()
        self.app.vfs = VFS()
        self.app.vfs.load_from_csv(PROJECT / "vfs_data/medium.csv")

    def test_exit_stops_script_before_any_further_output(self):
        """После уничтожения окна скрипт ничего в него не пишет."""
        with TemporaryDirectory() as directory:
            script = Path(directory) / "exit.sh"
            script.write_text("pwd\nexit\nls\n", encoding="utf-8")
            self.app.run_script(script)
        self.app.root.destroy.assert_called_once_with()
        self.assertEqual(self.app.write.call_args_list, [
            call(f"=== Скрипт: {script} ===\n"),
            call("$ pwd\n"),
            call("/\n"),
            call("$ exit\n"),
        ])

    def test_demo_finishes_with_window_open(self):
        """Демонстрационный скрипт возвращает управление пользователю."""
        self.app.run_script(PROJECT / "scripts/test_stage5.sh")
        self.app.root.destroy.assert_not_called()
        self.app.write.assert_called_with("=== Конец скрипта ===\n\n")

    def test_mac_window_moves_forward_and_releases_topmost(self):
        """Окно получает фокус и возвращается к обычному слою."""
        self.app.entry = Mock()
        with patch("emulator.sys.platform", "darwin"):
            self.app._show_window()
        self.app.root.deiconify.assert_called_once_with()
        self.app.root.lift.assert_called_once_with()
        self.app.entry.focus_force.assert_called_once_with()
        self.app.root.attributes.assert_called_once_with("-topmost", True)
        delay, callback, flag, value = self.app.root.after.call_args.args
        self.assertGreater(delay, 0)
        callback(flag, value)
        self.app.root.attributes.assert_called_with("-topmost", False)
