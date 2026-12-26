import pytest

import task_tracker


@pytest.fixture
def run(tmp_path, monkeypatch):
    """Run the menu in an empty folder with scripted answers."""
    monkeypatch.chdir(tmp_path)

    def _run(*answers):
        replies = iter(answers)
        monkeypatch.setattr("builtins.input", lambda _prompt="": next(replies))
        task_tracker.main()
        return task_tracker.load_tasks()

    return _run


def test_load_returns_empty_list_when_file_is_missing(tmp_path):
    assert task_tracker.load_tasks(tmp_path / "missing.txt") == []


def test_save_then_load_round_trip(tmp_path):
    path = tmp_path / "tasks.txt"
    task_tracker.save_tasks(["buy milk", "पढ़ाई"], path)
    assert task_tracker.load_tasks(path) == ["buy milk", "पढ़ाई"]


def test_added_tasks_survive_a_restart(run):
    run("2", "first", "4")
    assert run("2", "second", "4") == ["first", "second"]


def test_empty_task_is_rejected(run, capsys):
    assert run("2", "   ", "4") == []
    assert "Task cannot be empty." in capsys.readouterr().out


def test_view_lists_numbered_tasks(run, capsys):
    run("2", "first", "1", "4")
    assert "1. first" in capsys.readouterr().out


def test_delete_removes_the_chosen_task(run):
    assert run("2", "first", "2", "second", "3", "1", "4") == ["second"]


@pytest.mark.parametrize(
    "answer, message",
    [
        ("0", "Invalid task number."),
        ("5", "Invalid task number."),
        ("abc", "Please enter a number."),
    ],
)
def test_bad_delete_input_keeps_tasks(run, capsys, answer, message):
    assert run("2", "first", "3", answer, "4") == ["first"]
    assert message in capsys.readouterr().out


def test_unknown_option_shows_an_error(run, capsys):
    run("9", "4")
    assert "Invalid option." in capsys.readouterr().out
