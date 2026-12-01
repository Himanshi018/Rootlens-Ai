from pathlib import Path

import pytest
def test_validate_retrieval_path_rejects_symlink_outside_root(tmp_path: Path) -> None:
    allowed = tmp_path / "allowed"
    allowed.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()

    try:
        (allowed / "link").symlink_to(outside, target_is_directory=True)
    except OSError as exc:
        pytest.skip(f"Symlink creation unavailable: {exc}")

    config = SecurityConfig(allowed_read_paths=[str(allowed)])

    with pytest.raises(ValueError, match="Read path not allowed"):
        validate_retrieval_path(
            allowed / "link" / "secret.json",
            config=config,
            workspace_root=tmp_path,
        )