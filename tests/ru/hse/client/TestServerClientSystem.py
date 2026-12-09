import os
import time
import pytest
from subprocess import Popen, PIPE, STDOUT
from pathlib import Path
from random import randint
from threading import Event, Thread

from ru.hse.client.Client import Client


def _wait_server_ready(process: Popen, timeout_s: float = 12.0) -> None:
    ready = Event()

    def read_output():
        for line in process.stdout:
            if "Server is running on http://localhost:7000" in line:
                ready.set()

    Thread(target=read_output, daemon=True).start()
    deadline = time.monotonic() + timeout_s
    while not ready.wait(0.1):
        if process.poll() is not None:
            raise RuntimeError("Server exited before it was ready")
        if time.monotonic() >= deadline:
            raise RuntimeError("Server did not become ready within 12 seconds")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield "external-server"
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        jar_path = server_dir / "HomeTask04Java.jar"

        process = Popen(
            ["java", "-jar", jar_path.name],
            cwd=str(server_dir),
            stdin=PIPE,
            stdout=PIPE,
            stderr=STDOUT,
            text=True,
        )

        _wait_server_ready(process)

        yield "local-server"

        try:
            if process.stdin:
                process.stdin.write("stop\n")
                process.stdin.flush()
        except Exception:
            pass

        try:
            process.wait(timeout=5)
        except Exception:
            try:
                process.terminate()
                process.wait(timeout=3)
            except Exception:
                try:
                    process.kill()
                except Exception:
                    pass

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        # arrange
        rand_value = randint(0, 2000)
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = randint(0, 2000)
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)
