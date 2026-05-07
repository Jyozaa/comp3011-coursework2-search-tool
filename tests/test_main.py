from src import main


def test_invalid_command_is_handled(capsys):
    index_data, should_exit = main.handle_command("unknown", None)
    output = capsys.readouterr().out

    assert index_data is None
    assert should_exit is False
    assert "Unknown command" in output


def test_print_without_loaded_index_is_handled(capsys):
    index_data, should_exit = main.handle_command("print wisdom", None)
    output = capsys.readouterr().out

    assert index_data is None
    assert should_exit is False
    assert "No index loaded" in output


def test_find_without_loaded_index_is_handled(capsys):
    index_data, should_exit = main.handle_command("find good friends", None)
    output = capsys.readouterr().out

    assert index_data is None
    assert should_exit is False
    assert "No index loaded" in output


def test_missing_index_file_is_handled(monkeypatch, tmp_path, capsys):
    missing_path = tmp_path / "missing-index.json"
    monkeypatch.setattr(main, "DEFAULT_INDEX_PATH", missing_path)

    index_data, should_exit = main.handle_command("load", None)
    output = capsys.readouterr().out

    assert index_data is None
    assert should_exit is False
    assert f"Index file not found: {missing_path}" in output


def test_build_request_error_is_handled(monkeypatch, capsys):
    def raise_crawler_error(delay):
        raise main.CrawlerError("Could not fetch test page")

    monkeypatch.setattr(main, "crawl", raise_crawler_error)

    index_data, should_exit = main.handle_command("build", None)
    output = capsys.readouterr().out

    assert index_data is None
    assert should_exit is False
    assert "Error: Could not fetch test page" in output
