import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


@pytest.fixture(scope="module")
def server_url(tmp_path_factory):
    external_url = os.getenv("SERVER_URL")
    if external_url:
        yield external_url
        return

    java = shutil.which("java")
    if java is None:
        pytest.fail("The system tests require a JRE (Java 17 or newer)")

    jar = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
    work_dir = tmp_path_factory.mktemp("account-server")
    log_path = work_dir / "server.log"
    # Port zero lets the OS allocate a free port, including for parallel runs.
    with log_path.open("wb") as log, subprocess.Popen(
        [java, "-jar", str(jar), "0"],
        cwd=work_dir,
        stdin=subprocess.PIPE,
        stdout=log,
        stderr=subprocess.STDOUT,
        text=True,
    ) as process:
        try:
            deadline = time.monotonic() + 15
            while time.monotonic() < deadline:
                output = log_path.read_text(encoding="utf-8", errors="replace")
                if process.poll() is not None:
                    pytest.fail(f"Server exited with {process.returncode}:\n{output}")
                match = re.search(r"Listening on http://localhost:(\d+)/", output)
                if match:
                    break
                time.sleep(0.1)
            else:
                pytest.fail(
                    f"Server timed out:\n{log_path.read_text(errors='replace')}"
                )
            yield f"http://127.0.0.1:{match.group(1)}"
        finally:
            if process.poll() is None:
                try:
                    process.communicate("stop\n", timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.communicate()
                    pytest.fail("Server failed to stop in response to its stop command")
                if process.returncode:
                    pytest.fail(f"Server exited with code {process.returncode}")


class TestServerClientSystem:
    def test_client_register_success(self, server_url):
        client = Client(server_url, None)
        login = f"register_{uuid4().hex}"
        password = uuid4().hex

        account = client.register(login, password)

        assert account is not None
        assert isinstance(account.active_session, int)
        assert client.logout(account)

    def test_client_login_success(self, server_url):
        client = Client(server_url, None)
        login = f"relogin_{uuid4().hex}"
        password = uuid4().hex
        account = client.register(login, password)
        assert client.logout(account)

        account = client.login(login, password)

        assert account is not None
        assert isinstance(account.active_session, int)
        assert client.logout(account)

    def test_balance_after_deposit_and_withdraw(self, server_url):
        client = Client(server_url, None)
        account = client.register(f"balance_{uuid4().hex}", uuid4().hex)
        assert account is not None
        try:
            opening_balance = client.get_balance(account)
            assert client.deposit(account, 12.5) == pytest.approx(
                opening_balance + 12.5
            )
            assert client.withdraw(account, 2.5) == pytest.approx(opening_balance + 10)
            assert client.get_balance(account) == pytest.approx(opening_balance + 10)
        finally:
            client.logout(account)
