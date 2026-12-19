import importlib.metadata
from pathlib import Path

from errbot.utils import entry_point_plugins, find_roots

pytest_plugins = ["errbot.backends.test"]


class TestPackaging:
    def test_entry_point_registered(self):
        eps = importlib.metadata.entry_points(group="errbot.plugins")
        names = [ep.name for ep in eps]
        assert "helloworld" in names

        ep = next(ep for ep in eps if ep.name == "helloworld")
        plugin_cls = ep.load()
        assert plugin_cls.__name__ == "HelloWorld"

    def test_entry_point_discovers_plug_file(self):
        paths = entry_point_plugins("errbot.plugins")
        plug_files = [Path(p) / "helloWorld.plug" for p in paths if (Path(p) / "helloWorld.plug").exists()]
        assert plug_files, "Expected helloWorld.plug to be discoverable via errbot.plugins entry point"

    def test_repo_root_discovers_plug_file(self):
        repo_root = Path(__file__).resolve().parent.parent
        roots = find_roots(str(repo_root))
        expected = str(repo_root / "src" / "helloworld")
        assert expected in roots


class TestHelloWorldPlugin:
    def test_plugin_loads_and_shows_in_status(self, testbot):
        testbot.push_message("!status plugins")
        assert "HelloWorld" in testbot.pop_message()

    def test_help_helloworld(self, testbot):
        testbot.push_message("!help HelloWorld")
        response = testbot.pop_message()
        assert "hello" in response
        assert "this command says hello" in response

    def test_hello_command(self, testbot):
        testbot.push_message("!hello")
        assert testbot.pop_message() == "Hello World !"

    def test_hello_command_with_args(self, testbot):
        testbot.push_message("!hello world")
        assert testbot.pop_message() == "Hello World !"

    def test_callback_message_cookie(self, testbot):
        testbot.push_message("I would love a cookie right now")
        assert testbot.pop_message() == "What what somebody said cookie !?"

    def test_callback_message_ignores_other_messages(self, testbot):
        testbot.push_message("just saying hi")
        testbot.push_message("!hello")
        assert testbot.pop_message() == "Hello World !"
